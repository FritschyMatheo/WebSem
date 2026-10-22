# -*- coding: utf-8 -*-
"""Chapitre 0 — L'approche naïve : lister, lire, découper, associer.

Le cours commence par :
    for f in os.listdir("."):
        if not os.path.isfile(f): continue
        with open(f, errors="ignore") as fh: contenu = fh.read()
puis fabrique une table mot → liste de fichiers avec un simple split().

Ici on fait exactement pareil sur le dossier corpus/, sauf que chaque fichier
est une « fiche » structurée (Titre, Langage, Question, Mots-clés, Explication, Code).
"""
import os
from collections import defaultdict
from dataclasses import dataclass


@dataclass
class Document:
    nom: str          # nom du fichier sans extension, ex. « somme_python »
    titre: str
    langage: str      # python | c | java | c++
    question: str
    mots_cles: str
    explication: str
    code: str
    chemin: str

    @property
    def texte(self):
        """Texte indexé par le moteur (on n'indexe pas le code lui-même)."""
        return " ".join([self.titre, self.question, self.mots_cles, self.explication,
                         "langage " + self.langage])

    @property
    def sujet(self):
        """« somme » pour somme_python / somme_cpp : le nom sans son suffixe de langage.
        Les fiches somme_* sont les versions d'un même sujet (utilisé par « et ça en java ? »)."""
        for suffixe in SUFFIXES_LANGAGE:
            if self.nom.endswith(suffixe):
                return self.nom[:-len(suffixe)]
        return self.nom


# Convention de nommage du corpus : <sujet>_<suffixe>.txt (c++ → cpp).
SUFFIXES_LANGAGE = ("_python", "_c", "_java", "_cpp")


def lire_fiche(chemin):
    """Découpe une fiche « Clé : valeur » + bloc « Code : » en Document."""
    with open(chemin, encoding="utf-8", errors="ignore") as fh:
        lignes = fh.read().split("\n")

    champs = {}
    code = []
    dans_code = False
    for ligne in lignes:
        if dans_code:
            code.append(ligne)
        elif ligne.strip().startswith("Code :"):
            dans_code = True
        elif ":" in ligne:
            cle, _, valeur = ligne.partition(":")
            champs[cle.strip()] = valeur.strip()

    nom = os.path.splitext(os.path.basename(chemin))[0]
    return Document(
        nom=nom,
        titre=champs.get("Titre", nom),
        langage=champs.get("Langage", "?").lower(),
        question=champs.get("Question", ""),
        mots_cles=champs.get("Mots-clés", ""),
        explication=champs.get("Explication", ""),
        code="\n".join(code).strip("\n"),
        chemin=chemin,
    )


def charger_corpus(dossier="corpus"):
    """Étape 1 du cours : os.listdir() + os.path.isfile() + lecture. Variation « par extension » : .txt seulement."""
    documents = []
    for f in sorted(os.listdir(dossier)):
        chemin = os.path.join(dossier, f)
        if not os.path.isfile(chemin) or not f.endswith(".txt"):
            continue
        documents.append(lire_fiche(chemin))
    return documents


def index_naif(documents):
    """Étape 3 du cours : table mot → liste de fichiers, SANS aucune normalisation.

    C'est volontairement naïf : « Somme » ≠ « somme » ≠ « somme, ». Le chatbot
    l'affiche en mode explication pour montrer ce que corrigent les chapitres suivants.
    """
    index = defaultdict(list)
    for doc in documents:
        for mot in set(doc.texte.split()):
            index[mot].append(doc.nom)
    return index
