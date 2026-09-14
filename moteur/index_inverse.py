# -*- coding: utf-8 -*-
"""Chapitre 2 — Index inversé : le dictionnaire qui change le monde.

Au lieu de « quels mots contient ce document ? », on stocke
« quels documents contiennent ce mot ? » : mot → [doc_id, ...].
"""
from collections import defaultdict


def construire_index(docs_tokenises):
    """Code du cours : pour chaque document, pour chaque mot unique, on note le doc_id."""
    index = defaultdict(list)
    for doc_id, doc in enumerate(docs_tokenises):
        for mot in set(doc):
            index[mot].append(doc_id)
    return index


def rechercher_et(index, mots):
    """Documents contenant TOUS les mots (intersection d'ensembles)."""
    ensembles = [set(index.get(m, [])) for m in mots]
    return set.intersection(*ensembles) if ensembles else set()


def rechercher_ou(index, mots):
    """Documents contenant AU MOINS UN des mots (union d'ensembles)."""
    resultat = set()
    for m in mots:
        resultat |= set(index.get(m, []))
    return resultat


def compresser_index(index):
    """Variante du cours : delta encoding (on stocke les différences entre doc_id)."""
    index_compresse = {}
    for mot, liste in index.items():
        ids_tries = sorted(liste)
        delta = []
        prev = 0
        for doc_id in ids_tries:
            delta.append(doc_id - prev)
            prev = doc_id
        index_compresse[mot] = delta
    return index_compresse


def decompresser_liste(delta):
    """Opération inverse : on recumule les différences."""
    ids = []
    courant = 0
    for d in delta:
        courant += d
        ids.append(courant)
    return ids
