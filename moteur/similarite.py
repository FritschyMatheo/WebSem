# -*- coding: utf-8 -*-
"""Chapitre 9 — Similarité cosinus : mesurer la proximité.

cos(a, b) = (a · b) / (‖a‖ × ‖b‖), entre -1 (opposé) et 1 (identique).
"""
import math


def cosinus(v1, v2):
    """Code du cours, repris tel quel (fonctionne sur des listes Python)."""
    norm = sum(a * b for a, b in zip(v1, v2))
    den = math.sqrt(sum(a * a for a in v1)) * math.sqrt(sum(b * b for b in v2))
    return norm / den if den != 0 else 0


def cosinus_numpy(a, b):
    """Même formule avec numpy (pour les embeddings)."""
    import numpy as np
    den = np.linalg.norm(a) * np.linalg.norm(b)
    return float(a @ b / den) if den != 0 else 0.0


def cosinus_sklearn(vec_a, vec_b):
    """Version bibliothèque du cours : cosine_similarity([vec_a], [vec_b])[0][0]."""
    from sklearn.metrics.pairwise import cosine_similarity
    return float(cosine_similarity([vec_a], [vec_b])[0][0])
