# -*- coding: utf-8 -*-
"""Chapitre 4 — Stemming : « chat », « chats », « chatte » → « chat ».

Version « à la main » du cours : un Porter très simplifié pour le français.
Version bibliothèque : snowballstemmer (« french »).
"""


def stem(mot):
    """Le stemmer du cours, repris tel quel."""
    w = mot.lower()
    if len(w) <= 2:
        return w

    # Pluriels
    if w.endswith("aux"):
        w = w[:-2] + "al"
    elif w.endswith("s") and not w.endswith("ss"):
        w = w[:-1]

    # Suffixes verbaux (le cours liste « aient » deux fois, on le garde tel quel)
    for suf in ("aient", "aient", "er", "ir",
                "ant", "ent", "ez", "ons"):
        if w.endswith(suf) and len(w) > len(suf) + 1:
            w = w[:-len(suf)]
            break

    # -e final
    if w.endswith("e") and len(w) > 2:
        w = w[:-1]

    return w


_snowball = None


def stem_snowball(mot):
    """Version bibliothèque du cours : snowballstemmer.stemmer("french")."""
    global _snowball
    if _snowball is None:
        from snowballstemmer import stemmer
        _snowball = stemmer("french")
    return _snowball.stemWord(mot.lower())


def snowball_disponible():
    try:
        stem_snowball("test")
        return True
    except ImportError:
        return False


STEMMERS = {
    "cours": stem,
    "snowball": stem_snowball,
}


def obtenir_stemmer(nom):
    if nom not in STEMMERS:
        raise ValueError(f"Stemmer inconnu : {nom} (choix : {', '.join(STEMMERS)})")
    fonction = STEMMERS[nom]
    if nom == "snowball" and not snowball_disponible():
        raise ImportError("snowballstemmer n'est pas installé : pip install snowballstemmer")
    return fonction
