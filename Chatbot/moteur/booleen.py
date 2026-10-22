# -*- coding: utf-8 -*-
"""Chapitre 3 — Recherche booléenne : ET, OU, et la naissance de la logique.

On parse la requête comme une expression avec précédence : ET est prioritaire sur OU,
les parenthèses forcent l'ordre. Chaque atome devient un ensemble de doc_id.
"""

OPERATEURS = {"(", ")", "et", "ou"}


def evaluer_requete(requete, index, normaliser=None):
    """Parseur récursif du cours (descente récursive : ou → et → atome).

    `normaliser` (optionnel) est appliqué à chaque atome avant de consulter l'index
    (par exemple le stemming), pour que « chats » trouve « chat ».
    """
    tokens = requete.replace('(', ' ( ').replace(')', ' ) ').split()

    def parse_ou():
        gauche = parse_et()
        while tokens and tokens[0] == 'ou':
            tokens.pop(0)
            droite = parse_et()
            gauche = gauche | droite
        return gauche

    def parse_et():
        gauche = parse_atome()
        while tokens and tokens[0] == 'et':
            tokens.pop(0)
            droite = parse_atome()
            gauche = gauche & droite
        return gauche

    def parse_atome():
        if not tokens:                      # garde-fou absent du cours : requête tronquée
            return set()
        t = tokens.pop(0)
        if t == '(':
            res = parse_ou()
            if tokens and tokens[0] == ')':
                tokens.pop(0)               # )
            return res
        if normaliser is not None:
            t = normaliser(t)
        return set(index.get(t, []))

    return parse_ou()


def construire_expression(elements, operateur_defaut="et"):
    """Transforme une liste de termes et d'opérateurs en expression pour evaluer_requete.

    Une question en langage naturel n'a pas d'opérateurs entre ses mots : on insère
    l'opérateur par défaut entre deux termes voisins. Les « et » / « ou » / parenthèses
    déjà présents sont conservés. Exemple :
        ["somm", "list", "et", "(", "python", "ou", "java", ")"]
        → "somm et list et ( python ou java )"
    """
    sortie = []
    precedent = None  # "terme", "op", "(", ")"
    for e in elements:
        if e in ("et", "ou"):
            if precedent in ("terme", ")"):
                sortie.append(e)
                precedent = "op"
        elif e == "(":
            if precedent in ("terme", ")"):
                sortie.append(operateur_defaut)
            sortie.append(e)
            precedent = "("
        elif e == ")":
            if precedent in ("terme", ")"):
                sortie.append(e)
                precedent = ")"
        else:
            if precedent in ("terme", ")"):
                sortie.append(operateur_defaut)
            sortie.append(e)
            precedent = "terme"

    while sortie and sortie[-1] in ("et", "ou", "("):
        sortie.pop()
    if sortie.count("(") != sortie.count(")"):
        sortie = [s for s in sortie if s not in ("(", ")")]
    return " ".join(sortie)
