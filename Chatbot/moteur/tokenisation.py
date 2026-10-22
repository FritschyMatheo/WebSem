# -*- coding: utf-8 -*-
"""Chapitre 1 — Tokenisation : couper les mots en morceaux.

Version « à la main » du cours :
    def tokeniser(texte): return texte.lower().split()
    stopwords = {"le", "la", "les", "un", "une", "des", "du", "et", "ou", "dans", "sur", "avec"}
    def nettoyer_mots(mots): return [m for m in mots if m not in stopwords]

Version bibliothèque du cours : nltk.tokenize.word_tokenize + nltk.corpus.stopwords.
"""
import re

# Les mots vides donnés dans le cours...
STOPWORDS_COURS = {"le", "la", "les", "un", "une", "des", "du", "et", "ou", "dans", "sur", "avec"}

# ... complétés pour des questions posées à un chatbot (« comment faire la somme ... ? »).
STOPWORDS_QUESTIONS = {
    # articles, pronoms, prépositions, conjonctions
    "de", "d", "l", "au", "aux", "ce", "cet", "cette", "ces", "ca", "ça", "se", "sa", "son", "ses",
    "mon", "ma", "mes", "ton", "ta", "tes", "notre", "nos", "votre", "vos", "leur", "leurs",
    "je", "j", "tu", "il", "elle", "on", "nous", "vous", "ils", "elles", "me", "m", "te", "t",
    "y", "en", "ne", "n", "pas", "plus", "que", "qu", "qui", "quoi", "dont", "où", "à", "a",
    "par", "pour", "sans", "sous", "vers", "chez", "entre", "comme", "mais", "donc", "or", "ni",
    "car", "si", "est", "sont", "être", "été", "ai", "as", "avons", "avez", "ont", "avoir",
    "tout", "toute", "tous", "toutes", "chaque", "plusieurs", "eux", "lui", "uniquement",
    "seulement", "puis", "ensuite", "alors", "aussi", "très", "bien", "déjà", "encore", "même",
    "autre", "autres", "cela", "ceci", "celui", "celle", "ceux", "celles",
    # verbes et formules typiques d'une question
    "fait", "faire", "faut", "peut", "peux", "peut-on", "pouvoir", "veux", "veut", "voudrais",
    "souhaite", "aimerais", "besoin", "savoir", "sais", "comment", "quel", "quelle", "quels",
    "quelles", "est-ce", "exemple", "code", "donne", "donner", "montre", "montrer", "moi",
    "stp", "svp", "merci", "bonjour", "salut", "hello", "écrire", "écrit",
    # un peu d'anglais (pas « for » : c'est le mot-clé de la fiche « boucle for »)
    "the", "an", "of", "to", "in", "how", "do", "i", "you", "is", "are",
}

STOPWORDS = STOPWORDS_COURS | STOPWORDS_QUESTIONS

# Ponctuation retirée en début/fin de token (on garde + et # pour « c++ » et « c# »).
PONCTUATION = ".,;:!?()[]{}\"«»“”'’`-–—/\\|*=<>…"

# Élisions françaises : l'ordre → ordre, d'une → une, qu'il → il, c'est → est.
_ELISION = re.compile(r"\b(?:qu|[ljdmtsnc])['’](?=\w)")


def tokeniser(texte):
    """Le tokeniser du cours (lower + split), plus deux nettoyages que le cours
    signale comme problèmes : les élisions (« l'avocat ») et la ponctuation collée."""
    texte = _ELISION.sub("", texte.lower())
    mots = []
    for mot in texte.split():
        mot = mot.strip(PONCTUATION)
        if mot:
            mots.append(mot)
    return mots


def nettoyer_mots(mots):
    """Suppression des mots vides, exactement comme dans le cours."""
    return [m for m in mots if m not in STOPWORDS]


def tokeniser_nltk(texte):
    """Version bibliothèque du cours. Renvoie (tokens bruts, tokens sans stopwords nltk).

    Nécessite : pip install nltk ; python -m nltk.downloader punkt_tab stopwords
    Lève ImportError / LookupError si nltk ou ses données manquent.
    """
    from nltk.tokenize import word_tokenize
    from nltk.corpus import stopwords

    mots = word_tokenize(texte.lower(), language="french")
    stop = set(stopwords.words("french"))
    return mots, [m for m in mots if m not in stop]


def nltk_disponible():
    try:
        tokeniser_nltk("test de disponibilité")
        return True
    except Exception:
        return False
