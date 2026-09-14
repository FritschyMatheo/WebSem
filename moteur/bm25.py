# -*- coding: utf-8 -*-
"""Chapitre 6 — BM25 : quand TF-IDF fait de la musculation.

Score(q, d) = Σ IDF(qᵢ) × f(qᵢ, d) × (k₁ + 1) / (f(qᵢ, d) + k₁ × (1 - b + b × |d| / avg_dl))
avec k₁ = 1.5 et b = 0.75. Saturation de la fréquence + normalisation par la longueur.
"""
import math
from collections import Counter


def bm25_score(requete_mots, doc_idx, docs, df, N, k1=1.5, b=0.75):
    """Code du cours, repris tel quel."""
    longueurs = [len(d) for d in docs]
    avg_dl = sum(longueurs) / N
    ld = longueurs[doc_idx]
    freq = Counter(docs[doc_idx])
    score = 0.0
    for mot in requete_mots:
        if mot in freq:
            f = freq[mot]
            idf = math.log((N - df[mot] + 0.5) / (df[mot] + 0.5) + 1)
            num = f * (k1 + 1)
            den = f + k1 * (1 - b + b * ld / avg_dl)
            score += idf * num / den
    return score


def bm25_idf(mot, df, N):
    """La composante IDF de BM25 (différente de celle de TF-IDF)."""
    return math.log((N - df.get(mot, 0) + 0.5) / (df.get(mot, 0) + 0.5) + 1)


def bm25_details(requete_mots, doc_idx, docs, df, N, k1=1.5, b=0.75):
    """Même calcul que bm25_score mais renvoie la contribution de chaque terme (pour la trace)."""
    longueurs = [len(d) for d in docs]
    avg_dl = sum(longueurs) / N
    ld = longueurs[doc_idx]
    freq = Counter(docs[doc_idx])
    details = []
    for mot in dict.fromkeys(requete_mots):
        if mot in freq:
            f = freq[mot]
            idf = bm25_idf(mot, df, N)
            num = f * (k1 + 1)
            den = f + k1 * (1 - b + b * ld / avg_dl)
            details.append((mot, f, idf, idf * num / den))
    return details, ld, avg_dl


def bm25_tous(requete_mots, docs, df, N, k1=1.5, b=0.75):
    return [bm25_score(requete_mots, i, docs, df, N, k1, b) for i in range(N)]


def bm25_lib(docs_tokenises):
    """Version bibliothèque du cours : rank_bm25.BM25Okapi(list of list of tokens)."""
    from rank_bm25 import BM25Okapi
    return BM25Okapi(docs_tokenises)
