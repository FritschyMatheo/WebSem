# -*- coding: utf-8 -*-
"""Assemblage du pipeline : de la question posée au classement des fiches.

    question ──► tokenisation (chap. 1) ──► mots vides (chap. 1) ──► stemming (chap. 4)
             ──► index inversé (chap. 2) ──► scoring selon la méthode choisie :
                    booleen (3) · tfidf (5+9+10) · bm25 (6) · word2vec (8+9)
                    doc2vec (11) · whoosh (12)  [+ variantes bibliothèque]
             ──► filtre langage ──► classement (chap. 10) ──► réponse

La classe Trace enregistre chaque étape pour le mode « explication » du chatbot.
"""
import re
import sys
from dataclasses import dataclass, field

from .chargement import charger_corpus, index_naif, Document
from .tokenisation import tokeniser, nettoyer_mots, tokeniser_nltk, STOPWORDS
from .index_inverse import construire_index
from .booleen import evaluer_requete, construire_expression
from .stemming import obtenir_stemmer, stem as stem_cours, stem_snowball, snowball_disponible
from .tfidf import calculer_tfidf, vecteurs_tfidf, tfidf_sklearn
from .bm25 import bm25_score, bm25_details, bm25_idf, bm25_lib
from .similarite import cosinus, cosinus_numpy
from .ranking import vecteur_requete
from .embeddings import entrainer_skipgram, entrainer_word2vec, vecteur_moyen
from .doc2vec import entrainer_doc2vec, rechercher_doc2vec
from .whoosh_index import construire_index_whoosh, rechercher_whoosh


# --------------------------------------------------------------------------- langages
LANGAGES = ["python", "c", "java", "c++"]
ALIAS_LANGAGES = {"python": "python", "py": "python", "c": "c", "java": "java",
                  "c++": "c++", "cpp": "c++", "cplusplus": "c++"}

_MOTIFS_LANGAGE = [
    ("c++", re.compile(r"c\+\+|\bcpp\b|\bc plus plus\b")),
    ("python", re.compile(r"\bpython\b")),
    ("java", re.compile(r"\bjava\b")),
    # « c » seul est ambigu : on exige « en c », « langage c », « version c », ou « c » final.
    ("c", re.compile(r"(?:^|\b(?:en|langage|version|avec|pour|du|le)\s+)c(?=\s|$|[?.!,;])")),
]


def detecter_langage(question):
    q = question.lower()
    for nom, motif in _MOTIFS_LANGAGE:
        if motif.search(q):
            return nom
    return None


# --------------------------------------------------------------------------- méthodes
# nom → (description, paquet pip requis ou None)
METHODES = {
    "booleen":         ("chap. 3   recherche booléenne ET/OU sur l'index inversé (à la main)", None),
    "tfidf":           ("chap. 5+9 TF-IDF à la main + similarité cosinus", None),
    "tfidf-sklearn":   ("chap. 5+10 TfidfVectorizer + cosine_similarity (scikit-learn)", "scikit-learn"),
    "bm25":            ("chap. 6   BM25 à la main", None),
    "bm25-lib":        ("chap. 6   rank_bm25.BM25Okapi", "rank_bm25"),
    "word2vec":        ("chap. 8+9 Skip-gram à la main (numpy) + moyenne des vecteurs + cosinus", "numpy"),
    "word2vec-gensim": ("chap. 8+9 gensim Word2Vec + moyenne des vecteurs + cosinus", "gensim"),
    "doc2vec":         ("chap. 11  gensim Doc2Vec (infer_vector + most_similar)", "gensim"),
    "whoosh":          ("chap. 12  moteur Whoosh (StemmingAnalyzer + BM25F)", "whoosh"),
}
METHODES_EMBEDDINGS = {"word2vec", "word2vec-gensim", "doc2vec"}
_IMPORTS = {"scikit-learn": "sklearn", "rank_bm25": "rank_bm25", "numpy": "numpy",
            "gensim": "gensim", "whoosh": "whoosh"}


class MethodeIndisponible(Exception):
    pass


def paquet_disponible(paquet):
    if paquet is None:
        return True
    try:
        __import__(_IMPORTS[paquet])
        return True
    except ImportError:
        return False


# --------------------------------------------------------------------------- trace
class Trace:
    """Journal des étapes, rempli seulement si le mode explication est actif."""

    def __init__(self, actif=False):
        self.actif = actif
        self.lignes = []

    def titre(self, texte):
        if self.actif:
            self.lignes.append("")
            self.lignes.append(f"── {texte} " + "─" * max(0, 74 - len(texte) - 4))

    def ligne(self, texte=""):
        if self.actif:
            self.lignes.append(str(texte))

    def tableau(self, entetes, lignes):
        if not self.actif or not lignes:
            return
        cols = [list(entetes)] + [[str(c) for c in l] for l in lignes]
        largeurs = [max(len(l[i]) for l in cols) for i in range(len(entetes))]
        for n, l in enumerate(cols):
            self.lignes.append("  " + "  ".join(c.ljust(largeurs[i]) for i, c in enumerate(l)))
            if n == 0:
                self.lignes.append("  " + "  ".join("-" * w for w in largeurs))

    def texte(self):
        return "\n".join(self.lignes).strip("\n")


@dataclass
class Resultat:
    question: str
    methode: str
    langage: str | None
    classement: list = field(default_factory=list)   # [(Document, score), ...]
    trace: str = ""
    avertissement: str | None = None
    # Renseignés par la mémoire de dialogue (chap. 13, conversation.py) :
    question_initiale: str | None = None   # ce que l'utilisateur a tapé, si `question` a été reformulée
    contexte: str | None = None            # comment la question a été comprise (« ça » = fiche …)
    message: str | None = None             # réponse directe sans recherche (demande de précision)


# --------------------------------------------------------------------------- moteur
class Moteur:
    def __init__(self, dossier_corpus="corpus", stemmer="cours", notifier=None):
        self.notifier = notifier or (lambda msg: print(msg, file=sys.stderr))

        # Chapitre 0 : lister et lire
        self.documents = charger_corpus(dossier_corpus)
        if not self.documents:
            raise FileNotFoundError(f"Aucune fiche .txt dans {dossier_corpus}/")
        self.noms_docs = [d.nom for d in self.documents]
        self.position = {nom: i for i, nom in enumerate(self.noms_docs)}
        self.N = len(self.documents)

        # Chapitres 1 + 4 : normalisation de chaque document
        self.stemmer_nom = stemmer
        self.stem = obtenir_stemmer(stemmer)
        self.docs_tokenises = [self.pretraiter(d.texte) for d in self.documents]

        # Chapitre 0 (index naïf, pour comparaison) et chapitre 2 (index inversé)
        self.index_naif = index_naif(self.documents)
        self.index = construire_index(self.docs_tokenises)

        # Chapitres 5 + 10 : TF-IDF et vecteurs des documents
        self.vocabulaire, self.tf, self.df, self.idf = calculer_tfidf(self.docs_tokenises)
        self.positions_vocab = {mot: i for i, mot in enumerate(self.vocabulaire)}
        self.vecs_docs = vecteurs_tfidf(self.docs_tokenises, self.vocabulaire, self.tf, self.idf)

        self._modeles = {}   # modèles construits à la demande (sklearn, gensim, whoosh...)

    # ------------------------------------------------------------------ utilitaires
    def pretraiter(self, texte):
        """tokenisation → mots vides → stemming : le même traitement pour documents et questions."""
        return [self.stem(m) for m in nettoyer_mots(tokeniser(texte))]

    def sujets(self):
        """Liste (titre, [langages]) dans l'ordre alphabétique des fichiers."""
        vus = {}
        for d in self.documents:
            vus.setdefault(d.titre, []).append(d.langage)
        return [(t, sorted(l)) for t, l in vus.items()]

    def langages_du_sujet(self, sujet):
        """Langages dans lesquels existe la fiche d'un sujet (« somme » → [c, c++, java, python])."""
        return sorted(d.langage for d in self.documents if d.sujet == sujet)

    def methodes_disponibles(self):
        return [(nom, desc, paquet_disponible(paquet)) for nom, (desc, paquet) in METHODES.items()]

    def _charger(self, cle, fabrique, message):
        if cle not in self._modeles:
            self.notifier(message)
            self._modeles[cle] = fabrique()
        return self._modeles[cle]

    # ------------------------------------------------------------------ analyse de la question
    def _analyser_question(self, question, trace):
        bruts = tokeniser(question)
        sans_stop = nettoyer_mots(bruts)
        enleves = [m for m in bruts if m in STOPWORDS]

        trace.titre("Chapitre 1 — Tokenisation (à la main : lower() + split() + nettoyage)")
        trace.ligne(f"Tokens bruts       : {bruts}")
        trace.ligne(f"Mots vides enlevés : {enleves}")
        trace.ligne(f"Tokens conservés   : {sans_stop}")
        if trace.actif:
            try:
                mots_nltk, propres_nltk = tokeniser_nltk(question)
                trace.ligne(f"Avec nltk          : {mots_nltk}")
                trace.ligne(f"  sans stopwords nltk : {propres_nltk}")
            except Exception as e:
                trace.ligne(f"(nltk indisponible : {type(e).__name__})")

        stems = [self.stem(m) for m in sans_stop]
        trace.titre(f"Chapitre 4 — Stemming (stemmer utilisé : {self.stemmer_nom})")
        avec_snowball = trace.actif and snowball_disponible()
        lignes = []
        for m in sans_stop:
            l = [m, stem_cours(m)]
            if avec_snowball:
                l.append(stem_snowball(m))
            lignes.append(l)
        trace.tableau(["mot", "stem (cours)"] + (["stem (snowball)"] if avec_snowball else []), lignes)
        trace.ligne(f"Requête normalisée : {stems}")
        return bruts, sans_stop, stems

    def _tracer_index(self, sans_stop, stems, trace):
        if not trace.actif:
            return
        trace.titre("Chapitres 0 et 2 — Index naïf (mots exacts) vs index inversé (normalisé)")
        lignes = []
        for mot, st in zip(sans_stop, stems):
            postings = self.index.get(st, [])
            apercu = ", ".join(self.noms_docs[i] for i in postings[:4]) + (" …" if len(postings) > 4 else "")
            lignes.append([mot, len(self.index_naif.get(mot, [])), st, len(postings), apercu])
        trace.tableau(["mot", "docs (naïf)", "stem", "docs (index)", "aperçu"], lignes)
        trace.ligne(f"Index inversé : {len(self.index)} termes pour {self.N} documents "
                    f"(vocabulaire brut naïf : {len(self.index_naif)} formes)")

    # ------------------------------------------------------------------ recherche
    def rechercher(self, question, methode="tfidf", langage=None, k=3, explication=False, sujet=None):
        """`sujet` (Document.sujet) restreint les candidats à un sujet : c'est ce que fait « ça »
        dans « et ça en java ? » (chap. 13). Post-filtre, comme le langage."""
        if methode not in METHODES:
            raise ValueError(f"Méthode inconnue : {methode} (choix : {', '.join(METHODES)})")
        trace = Trace(explication)
        trace.titre("Question")
        trace.ligne(question)

        bruts, sans_stop, stems = self._analyser_question(question, trace)

        lang = ALIAS_LANGAGES.get(langage.lower()) if langage else detecter_langage(question)
        trace.titre("Langage demandé")
        trace.ligne(f"{lang or 'aucun (tous les langages)'}"
                    + (" — imposé" if langage else " — détecté dans la question" if lang else ""))
        if sujet:
            trace.ligne(f"Sujet imposé par le contexte : {sujet} (fiches {sujet}_*)")

        self._tracer_index(sans_stop, stems, trace)

        avertissement = None
        if not stems and methode != "whoosh":
            scores = {}
            avertissement = "Il ne reste aucun mot significatif après suppression des mots vides."
        else:
            scores = self._scorer(methode, question, stems, trace)

        candidats = list(scores.items())
        if lang:
            candidats = [(i, s) for i, s in candidats if self.documents[i].langage == lang]
        if sujet:
            candidats = [(i, s) for i, s in candidats if self.documents[i].sujet == sujet]
        if methode not in METHODES_EMBEDDINGS:
            candidats = [(i, s) for i, s in candidats if s > 0]
        candidats.sort(key=lambda x: (-x[1], self.noms_docs[x[0]]))

        trace.titre(f"Chapitre 10 — Classement final ({methode}"
                    + (f", filtré sur {lang}" if lang else "")
                    + (f", sujet {sujet}" if sujet else "") + ")")
        trace.tableau(["rang", "document", "score"],
                      [[r + 1, self.noms_docs[i], f"{s:.4f}"] for r, (i, s) in enumerate(candidats[:max(k, 5)])])
        if not candidats:
            trace.ligne("aucun document avec un score > 0")

        classement = [(self.documents[i], float(s)) for i, s in candidats[:k]]
        if methode in METHODES_EMBEDDINGS and classement and classement[0][1] < 0.3:
            avertissement = "Score faible : la réponse est peu sûre (les embeddings sont entraînés sur un tout petit corpus)."
        return Resultat(question, methode, lang, classement, trace.texte(), avertissement)

    def comparer(self, question, langage=None, k=3):
        """La même question avec chaque méthode disponible. Renvoie {methode: Resultat | message}."""
        sorties = {}
        for nom in METHODES:
            try:
                sorties[nom] = self.rechercher(question, nom, langage, k)
            except MethodeIndisponible as e:
                sorties[nom] = str(e)
        return sorties

    # ------------------------------------------------------------------ scoring
    def _scorer(self, methode, question, stems, trace):
        fonction = getattr(self, "_scores_" + methode.replace("-", "_"))
        try:
            return fonction(question, stems, trace)
        except ImportError as e:
            paquet = METHODES[methode][1]
            raise MethodeIndisponible(
                f"La méthode « {methode} » demande le paquet {paquet} : pip install {paquet}") from e

    def _scores_booleen(self, question, stems, trace):
        elements = []
        for t in question.replace("(", " ( ").replace(")", " ) ").split():
            tl = t.lower()
            if tl in ("(", ")", "et", "ou"):
                elements.append(tl)
            else:
                elements.extend(self.pretraiter(t))
        expression = construire_expression(elements, "et")
        ensemble = evaluer_requete(expression, self.index)
        trace.titre("Chapitre 3 — Recherche booléenne (ET prioritaire sur OU)")
        trace.ligne(f"Expression : {expression}")
        trace.ligne(f"→ {len(ensemble)} document(s) : {sorted(self.noms_docs[i] for i in ensemble)[:8]}"
                    + (" …" if len(ensemble) > 8 else ""))
        if not ensemble and "ou" not in elements:
            expression = construire_expression(elements, "ou")
            ensemble = evaluer_requete(expression, self.index)
            trace.ligne(f"Aucun document ne contient TOUS les termes → on réessaie avec OU : {expression}")
            trace.ligne(f"→ {len(ensemble)} document(s)")
        trace.ligne("Le booléen répond oui/non : tous les documents retenus ont le score 1 (pas de classement).")
        return {i: 1.0 for i in ensemble}

    def _scores_tfidf(self, question, stems, trace):
        vq = vecteur_requete(stems, self.vocabulaire, self.idf, self.positions_vocab)
        trace.titre("Chapitre 5 — TF-IDF de la requête (à la main)")
        trace.ligne(f"N = {self.N} documents ; idf(mot) = log(N / df) ; poids = tf(requête) × idf")
        lignes = []
        for mot in dict.fromkeys(stems):
            if mot in self.idf:
                lignes.append([mot, stems.count(mot), self.df[mot], f"{self.idf[mot]:.3f}",
                               f"{stems.count(mot) * self.idf[mot]:.3f}"])
            else:
                lignes.append([mot, stems.count(mot), 0, "—", "absent du vocabulaire"])
        trace.tableau(["terme", "tf", "df", "idf", "poids"], lignes)

        scores = {i: cosinus(vq, self.vecs_docs[i]) for i in range(self.N)}
        trace.titre("Chapitre 9 — Similarité cosinus requête / documents")
        trace.ligne("cos(q, d) = (q · d) / (‖q‖ × ‖d‖) ; contributions q_mot × d_mot pour les meilleurs documents :")
        for i in sorted(scores, key=lambda j: -scores[j])[:3]:
            contribs = [(m, self.tf[i][m] * self.idf[m] * vq[self.positions_vocab[m]])
                        for m in dict.fromkeys(stems) if m in self.idf and self.tf[i][m]]
            detail = ", ".join(f"{m}={c:.2f}" for m, c in contribs) or "aucun terme commun"
            trace.ligne(f"  {self.noms_docs[i]:<32} cos = {scores[i]:.4f}   [{detail}]")
        return scores

    def _scores_tfidf_sklearn(self, question, stems, trace):
        from sklearn.metrics.pairwise import cosine_similarity
        vec, X = self._charger("sklearn", lambda: tfidf_sklearn(self.docs_tokenises),
                               "Construction de la matrice TF-IDF scikit-learn…")
        vq = vec.transform([" ".join(stems)])
        sims = cosine_similarity(vq, X)[0]
        trace.titre("Chapitre 5 — TfidfVectorizer (scikit-learn)")
        trace.ligne(f"Matrice X : {X.shape[0]} documents × {X.shape[1]} termes ; "
                    "idf = ln((1+N)/(1+df)) + 1 ; vecteurs normalisés (L2)")
        lignes = []
        for mot in dict.fromkeys(stems):
            if mot in vec.vocabulary_:
                lignes.append([mot, f"{vec.idf_[vec.vocabulary_[mot]]:.3f}"])
            else:
                lignes.append([mot, "absent du vocabulaire"])
        trace.tableau(["terme", "idf sklearn"], lignes)
        trace.ligne("Chapitre 10 — scores = cosine_similarity(vq, X)[0]")
        return {i: float(sims[i]) for i in range(self.N)}

    def _scores_bm25(self, question, stems, trace):
        scores = {i: bm25_score(stems, i, self.docs_tokenises, self.df, self.N) for i in range(self.N)}
        trace.titre("Chapitre 6 — BM25 à la main (k1 = 1.5, b = 0.75)")
        lignes = [[m, self.df.get(m, 0), f"{bm25_idf(m, self.df, self.N):.3f}"] for m in dict.fromkeys(stems)]
        trace.tableau(["terme", "df", "idf BM25"], lignes)
        for i in sorted(scores, key=lambda j: -scores[j])[:3]:
            details, ld, avg_dl = bm25_details(stems, i, self.docs_tokenises, self.df, self.N)
            detail = ", ".join(f"{m}(f={f})={c:.2f}" for m, f, _, c in details) or "aucun terme commun"
            trace.ligne(f"  {self.noms_docs[i]:<32} score = {scores[i]:.3f}  |d|={ld} avg_dl={avg_dl:.1f}  [{detail}]")
        return scores

    def _scores_bm25_lib(self, question, stems, trace):
        bm = self._charger("bm25lib", lambda: bm25_lib(self.docs_tokenises), "Construction de BM25Okapi (rank_bm25)…")
        sc = bm.get_scores(stems)
        trace.titre("Chapitre 6 — rank_bm25.BM25Okapi")
        trace.ligne("scores = bm25.get_scores(tokens_requete)  (k1 = 1.5, b = 0.75, epsilon = 0.25 par défaut)")
        return {i: float(sc[i]) for i in range(self.N)}

    def _scores_embeddings(self, cle, fabrique, message, stems, trace, titre):
        modele, vecs_docs = self._charger(cle, fabrique, message)
        trace.titre(titre)
        trace.ligne(f"{modele.origine} : {len(modele.mot2idx)} mots, {modele.dim} dimensions")
        trace.ligne("Chapitre 7 — plus proches voisins de chaque terme de la requête :")
        for m in dict.fromkeys(stems):
            voisins = modele.plus_proches(m, 4)
            if voisins:
                trace.ligne(f"  {m:<14} → " + ", ".join(f"{v} ({s:.2f})" for v, s in voisins))
            else:
                trace.ligne(f"  {m:<14} → inconnu du modèle")
        vq = vecteur_moyen(stems, modele)
        trace.ligne("Chapitre 9 — vecteur requête = moyenne des vecteurs de ses mots ; "
                    "score = cosinus(vecteur requête, vecteur document)")
        return {i: cosinus_numpy(vq, vecs_docs[i]) for i in range(self.N)}

    def _scores_word2vec(self, question, stems, trace):
        def fabrique():
            modele, nb = entrainer_skipgram(self.docs_tokenises)
            return modele, [vecteur_moyen(d, modele) for d in self.docs_tokenises]
        return self._scores_embeddings(
            "skipgram", fabrique,
            "Entraînement du Skip-gram à la main (numpy) : première utilisation, quelques secondes…",
            stems, trace, "Chapitre 8 — Skip-gram avec negative sampling (à la main)")

    def _scores_word2vec_gensim(self, question, stems, trace):
        def fabrique():
            modele = entrainer_word2vec(self.docs_tokenises)
            return modele, [vecteur_moyen(d, modele) for d in self.docs_tokenises]
        return self._scores_embeddings(
            "word2vec", fabrique, "Entraînement de gensim Word2Vec…",
            stems, trace, "Chapitre 8 — Word2Vec (gensim, sg=1, negative=3, epochs=100)")

    def _scores_doc2vec(self, question, stems, trace):
        modele = self._charger("doc2vec", lambda: entrainer_doc2vec(self.docs_tokenises, self.noms_docs),
                               "Entraînement de gensim Doc2Vec…")
        vq, similaires = rechercher_doc2vec(modele, stems)
        trace.titre("Chapitre 11 — Doc2Vec (gensim, vector_size=50, window=3, epochs=40)")
        trace.ligne(f"vq = modele.infer_vector({stems}) → vecteur de {len(vq)} dimensions")
        trace.ligne("scores = modele.dv.most_similar([vq])  (cosinus avec le vecteur appris de chaque fiche)")
        return {self.position[nom]: float(s) for nom, s in similaires if nom in self.position}

    def _scores_whoosh(self, question, stems, trace):
        ix = self._charger("whoosh", lambda: construire_index_whoosh(self.documents, self.stem, STOPWORDS),
                           "Construction de l'index Whoosh…")
        requete, resultats = rechercher_whoosh(ix, question)
        trace.titre("Chapitre 12 — Whoosh")
        trace.ligne(f"Requête analysée par Whoosh : {requete}")
        trace.ligne("Scoring BM25F de Whoosh sur le champ « contenu » (StemmingAnalyzer avec notre stemmer)")
        return {self.position[nom]: s for nom, s in resultats if nom in self.position}
