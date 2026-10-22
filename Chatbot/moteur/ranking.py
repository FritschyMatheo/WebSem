# -*- coding: utf-8 -*-
"""Chapitre 10 — Ranking : trier par pertinence.

Au lieu de répondre « oui ou non », on classe les documents par score
de similarité avec la requête. À la main : vecteur TF-IDF de la requête
puis produit scalaire (ou cosinus) avec chaque document. Avec sklearn :
TfidfVectorizer + cosine_similarity.
"""
from collections import Counter

from .similarite import cosinus


def vecteur_requete(mots, vocabulaire, idf, positions=None):
    """Code du cours : vecteur TF-IDF de la requête, aligné sur le vocabulaire.

    `positions` (dict mot → indice) évite le vocabulaire.index(mot) du cours,
    qui est en O(V) par mot ; le résultat est identique.
    """
    if positions is None:
        positions = {mot: i for i, mot in enumerate(vocabulaire)}
    v = [0.0] * len(vocabulaire)
    compteur = Counter(mots)
    for mot in set(mots):
        if mot in idf:
            idx = positions[mot]
            v[idx] = compteur[mot] * idf[mot]
    return v


def classer_produit_scalaire(vq, vecs_docs, noms_docs):
    """Classement du cours (à la main) : produit scalaire requête · document, tri décroissant."""
    N = len(vecs_docs)
    scores = [(noms_docs[i], sum(a * b for a, b in zip(vq, vecs_docs[i])))
              for i in range(N)]
    scores.sort(key=lambda x: -x[1])
    return scores


def classer_cosinus(vq, vecs_docs, noms_docs):
    """Même chose avec le cosinus du chapitre 9 : insensible à la longueur des documents."""
    scores = [(noms_docs[i], cosinus(vq, vecs_docs[i])) for i in range(len(vecs_docs))]
    scores.sort(key=lambda x: -x[1])
    return scores


def classer_sklearn(vectorizer, X, requete_tokens, noms_docs):
    """Version bibliothèque du cours : vq = vectorizer.transform([requete]) ; cosine_similarity(vq, X)."""
    from sklearn.metrics.pairwise import cosine_similarity

    vq = vectorizer.transform([" ".join(requete_tokens)])
    sims = cosine_similarity(vq, X)[0]
    resultats = sorted(zip(noms_docs, (float(s) for s in sims)), key=lambda x: -x[1])
    return resultats, sims
