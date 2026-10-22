# -*- coding: utf-8 -*-
"""Chapitre 5 — TF-IDF : pondérer les mots qui comptent vraiment.

    TF     = fréquence du mot dans le document
    IDF    = log(N / nombre de docs contenant le mot)
    TF-IDF = TF × IDF

Version « à la main » avec Counter + math.log, puis sklearn.TfidfVectorizer.
"""
import math
from collections import Counter


def calculer_tfidf(docs):
    """Code du cours, généralisé à N documents. Renvoie (vocabulaire, tf, df, idf).

    tf[i]     : Counter des mots du document i
    df[mot]   : nombre de documents contenant le mot
    idf[mot]  : log(N / df[mot])
    """
    N = len(docs)
    vocabulaire = sorted(set(m for doc in docs for m in doc))

    # TF : fréquence de chaque mot dans chaque document
    tf = [Counter(doc) for doc in docs]

    # IDF : log(N / df)
    df = Counter()
    for compteur in tf:
        for mot in compteur:
            df[mot] += 1
    idf = {mot: math.log(N / df[mot]) for mot in vocabulaire}

    return vocabulaire, tf, df, idf


def vecteurs_tfidf(docs, vocabulaire, tf, idf):
    """Chapitre 10 (à la main) : un vecteur TF-IDF par document, aligné sur le vocabulaire."""
    vecs_docs = []
    for i in range(len(docs)):
        v = [tf[i][mot] * idf[mot] for mot in vocabulaire]
        vecs_docs.append(v)
    return vecs_docs


def poids_document(doc_idx, tf, idf):
    """Les poids TF-IDF non nuls d'un document, sous forme de dict (pour l'affichage)."""
    return {mot: tf[doc_idx][mot] * idf[mot] for mot in tf[doc_idx]}


def tfidf_sklearn(docs_tokenises):
    """Version bibliothèque du cours : TfidfVectorizer.

    Nos documents sont déjà tokenisés et stemmés : on désactive donc le prétraitement
    de sklearn (tokenizer=str.split) pour comparer à armes égales avec la version à la main.
    Différences à connaître : sklearn utilise idf = ln((1+N)/(1+df)) + 1 et normalise
    chaque vecteur en norme L2.
    """
    from sklearn.feature_extraction.text import TfidfVectorizer

    vec = TfidfVectorizer(tokenizer=str.split, preprocessor=None, lowercase=False, token_pattern=None)
    X = vec.fit_transform([" ".join(doc) for doc in docs_tokenises])
    return vec, X
