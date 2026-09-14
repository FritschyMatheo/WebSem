# -*- coding: utf-8 -*-
"""Chapitres 7 et 8 — Word embeddings et Skip-gram avec negative sampling.

« You shall know a word by the company it keeps. » (Firth, 1957)
Un mot est défini par son contexte : on entraîne un petit réseau à distinguer
les vrais voisins (positifs) de mots tirés au hasard (négatifs). Après entraînement,
la matrice W contient un vecteur par mot.

Version « à la main » : la classe SkipGram du cours (numpy).
Version bibliothèque : gensim.models.Word2Vec(sg=1).
"""
import numpy as np


def sigmoide(x):
    """1 / (1 + exp(-x)), bornée pour éviter les débordements de exp()."""
    return 1.0 / (1.0 + np.exp(-np.clip(x, -30, 30)))


class SkipGram:
    """Le réseau du cours : W (mot → couche cachée) et C (couche cachée → contexte).

    La boucle sur les négatifs est vectorisée (on tire les 5 négatifs d'un coup),
    sinon le calcul est identique à celui du cours.
    """

    def __init__(self, vocab_size, dim=50, seed=None):
        self.dim = dim
        self._rng = np.random.default_rng(seed)
        self.W = self._rng.standard_normal((vocab_size, dim)) * 0.01  # mot → hidden
        self.C = self._rng.standard_normal((dim, vocab_size)) * 0.01  # hidden → contexte

    def train(self, pairs, neg_samples=5, lr=0.05):
        V = self.C.shape[1]
        for center, pos_ctx in pairs:
            h = self.W[center]

            # Exemple positif : on veut sigmoïde(C[:,pos] · h) → 1
            sig = sigmoide(self.C[:, pos_ctx] @ h)
            grad_h = self.C[:, pos_ctx] * (sig - 1)
            self.C[:, pos_ctx] -= lr * h * (sig - 1)

            # Exemples négatifs : on veut sigmoïde(C[:,neg] · h) → 0
            negs = self._rng.integers(0, V, neg_samples)
            sig_neg = sigmoide(self.C[:, negs].T @ h)
            grad_h += self.C[:, negs] @ sig_neg
            self.C[:, negs] -= lr * np.outer(h, sig_neg)

            self.W[center] -= lr * grad_h

    def embedding(self, word_idx):
        return self.W[word_idx]


def generer_paires(docs_idx, fenetre=2):
    """Fenêtre glissante : (mot_central, mot_contexte) pour chaque voisin à ± fenêtre."""
    paires = []
    for doc in docs_idx:
        for i, centre in enumerate(doc):
            for j in range(max(0, i - fenetre), min(len(doc), i + fenetre + 1)):
                if j != i:
                    paires.append((centre, doc[j]))
    return paires


class ModeleMots:
    """Interface commune aux deux versions : vecteur(mot) et plus_proches(mot, k)."""

    def __init__(self, matrice, mot2idx, origine):
        self.M = np.asarray(matrice, dtype=float)
        self.mot2idx = dict(mot2idx)
        self.idx2mot = {i: m for m, i in self.mot2idx.items()}
        self.dim = self.M.shape[1]
        self.origine = origine
        normes = np.linalg.norm(self.M, axis=1, keepdims=True)
        normes[normes == 0] = 1.0
        self._M_norm = self.M / normes

    def __contains__(self, mot):
        return mot in self.mot2idx

    def vecteur(self, mot):
        i = self.mot2idx.get(mot)
        return None if i is None else self.M[i]

    def plus_proches(self, mot, k=3):
        """Équivalent de model.wv.most_similar(mot) : cosinus contre tout le vocabulaire."""
        i = self.mot2idx.get(mot)
        if i is None:
            return []
        sims = self._M_norm @ self._M_norm[i]
        ordre = np.argsort(-sims)
        return [(self.idx2mot[j], float(sims[j])) for j in ordre if j != i][:k]


def entrainer_skipgram(docs_tokenises, dim=50, fenetre=2, epochs=12, neg_samples=5, lr=0.05, seed=42):
    """Version « à la main » : construit le vocabulaire, les paires, puis entraîne SkipGram.

    Renvoie (ModeleMots, nombre de paires).
    """
    vocab = sorted(set(m for d in docs_tokenises for m in d))
    mot2idx = {m: i for i, m in enumerate(vocab)}
    docs_idx = [[mot2idx[m] for m in d] for d in docs_tokenises]
    paires = np.array(generer_paires(docs_idx, fenetre), dtype=int)

    modele = SkipGram(len(vocab), dim, seed)
    rng = np.random.default_rng(seed)
    for _ in range(epochs):
        rng.shuffle(paires)
        modele.train(paires, neg_samples=neg_samples, lr=lr)

    return ModeleMots(modele.W, mot2idx, "Skip-gram à la main (numpy)"), len(paires)


def entrainer_word2vec(docs_tokenises, dim=50, fenetre=2, epochs=100, seed=42):
    """Version bibliothèque du cours : Word2Vec(sentences, vector_size=50, window=2, sg=1, negative=3, epochs=100)."""
    from gensim.models import Word2Vec

    model = Word2Vec(docs_tokenises, vector_size=dim, window=fenetre, sg=1, negative=3,
                     epochs=epochs, min_count=1, seed=seed, workers=1)
    wv = model.wv
    return ModeleMots(wv.vectors, wv.key_to_index, "gensim Word2Vec (skip-gram)")


def vecteur_moyen(tokens, modele):
    """Chapitre 9, « application magique » : le vecteur d'un document (ou d'une requête)
    est la moyenne des vecteurs de ses mots. Vecteur nul si aucun mot n'est connu."""
    vecs = [modele.vecteur(m) for m in tokens]
    vecs = [v for v in vecs if v is not None]
    if not vecs:
        return np.zeros(modele.dim)
    return np.mean(vecs, axis=0)
