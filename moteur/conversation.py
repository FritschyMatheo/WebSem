# -*- coding: utf-8 -*-
"""Chapitre 13 — Mémoire de dialogue : comprendre « et ça en java ? ».

Le moteur des chapitres 1 à 12 répond à une question isolée. Dans une boucle
read-eval-print, l'utilisateur enchaîne :

    vous > quel code fait la somme d'une liste ?
    vous > et en C ?                  ← même sujet, autre langage
    vous > et ça en java ?            ← idem, avec l'anaphore « ça »
    vous > et le maximum ?            ← autre sujet, langage repris du contexte
    vous > une autre ?                ← piste suivante du dernier classement

Ces questions sont elliptiques : elles ne se comprennent qu'avec la réponse
précédente. Résolution « à la main », sans bibliothèque :

  1. repérer les indices de suite : « et » en tête, une anaphore (« ça »,
     « pareil », « le même », « cette fonction »…) ou une question réduite à un
     nom de langage (« en java ? ») ;
  2. décider ce qui est nouveau (un langage ? un sujet ?) et ce qui est repris ;
  3. réécrire une question complète (query rewriting) que le moteur traite comme
     n'importe quelle autre. « ça » devient en plus un filtre sur le sujet de la
     dernière fiche, comme le langage est déjà un filtre sur Document.langage.
"""
import re
from dataclasses import dataclass, field

from .pipeline import Resultat, Trace, ALIAS_LANGAGES, detecter_langage
from .tokenisation import tokeniser, nettoyer_mots

# Pronoms qui renvoient à la réponse précédente (tokens bruts, avant mots vides).
ANAPHORES = {"ça", "ca", "cela", "celui-là", "celle-là", "celui-ci", "celle-ci", "pareil", "idem"}

# Tournures équivalentes : « ce code », « cette fonction », « la même chose ».
_TOURNURE = re.compile(
    r"\b(?:ce|cet|cette)\s+(?:code|fonction|programme|exemple|algo|algorithme|solution|truc|fiche|réponse)\b"
    r"|\b(?:le|la)\s+même(?:\s+chose)?\b")

# Mots qui demandent la piste suivante du classement (« une autre ? », « la suivante »).
SUIVANT = {"autre", "autres", "suivant", "suivante", "alternative", "encore"}

# Mots qui ne désignent jamais un sujet à eux seuls : on les ignore pour décider
# si la question apporte un contenu nouveau (« et ça, traduis en java »).
# Attention : pas de mot qui est un sujet du corpus (« fonction », « programme », « sinon »…).
MARQUEURS = ANAPHORES | SUIVANT | {
    "version", "langage", "traduis", "traduire", "traduction", "traduit", "réécris", "réécrire",
    "reecris", "reecrire", "adapte", "adapter", "maintenant", "plutôt", "plutot",
    "solution", "fiche", "réponse", "reponse", "chose", "truc", "ok", "d'accord",
    "daccord", "voir", "équivalent", "equivalent", "là",
}

_DEBUT_SUITE = re.compile(r"^\s*(?:(?:et|puis|ensuite|ok|d'accord|maintenant)\b[\s,]*)+", re.I)
_FIN = re.compile(r"[\s?!.,;:]+$")

# Mention de langage à retirer d'une question avant d'en changer :
# « en C », « langage python », « c++ », « version java »…  (« c » seul : mêmes garde-fous que detecter_langage)
_MENTION_LANGAGE = re.compile(
    r"\s*(?:\b(?:en|langage|version|avec|pour|du|le|sous)\s+)?(?:c\+\+|\bcpp\b|\bc plus plus\b|\bpython\b|\bjava\b)"
    r"|\s*\b(?:en|langage|version|avec|pour|du|le)\s+c(?=\s|$|[?.!,;])", re.I)

LIBELLES = {
    "autonome":      "question autonome : on cherche telle quelle",
    "langage":       "même sujet que la réponse précédente, dans un autre langage",
    "sujet":         "nouveau sujet, langage repris de la réponse précédente",
    "autre_piste":   "afficher la piste suivante du dernier classement",
    "ambigu":        "référence au contexte sans rien de nouveau : on demande une précision",
    "sans_contexte": "question elliptique mais aucune réponse précédente",
}


def retirer_langage(question):
    """« la somme d'une liste en C ? » → « la somme d'une liste »."""
    q = _MENTION_LANGAGE.sub("", question)
    return _FIN.sub("", re.sub(r"\s+", " ", q)).strip()


def nettoyer_suite(question):
    """« et le maximum ? » → « le maximum »."""
    return _FIN.sub("", _DEBUT_SUITE.sub("", question.strip())).strip()


@dataclass
class Comprehension:
    genre: str                       # clé de LIBELLES
    question: str                    # question envoyée au moteur (reformulée si besoin)
    langage: str | None = None       # langage explicite dans la suite
    sujet: str | None = None         # sujet imposé par « ça » (Document.sujet)
    indices: list = field(default_factory=list)
    resume: str | None = None        # phrase pour l'utilisateur


class Conversation:
    """Enveloppe le Moteur avec la mémoire de la dernière réponse."""

    def __init__(self, moteur):
        self.moteur = moteur
        self.oublier()

    def oublier(self):
        self.derniere_question = None    # telle que cherchée (donc déjà reformulée)
        self.derniere_fiche = None       # Document affiché en réponse
        self.dernier_resultat = None
        self.piste = 0                   # position dans le classement (pour « une autre ? »)

    # ------------------------------------------------------------------ ce que désigne « ça »
    @property
    def langage_contexte(self):
        if self.derniere_fiche:
            return self.derniere_fiche.langage
        if self.dernier_resultat:
            return self.dernier_resultat.langage
        return None

    def description_contexte(self):
        if self.derniere_fiche:
            d = self.derniere_fiche
            return f"{d.titre} [{d.langage}] (fiche {d.nom})"
        if self.derniere_question:
            return f"« {self.derniere_question} » (restée sans réponse)"
        return None

    # ------------------------------------------------------------------ analyse
    def comprendre(self, question):
        q = question.strip()
        bruts = tokeniser(q)
        indices = []
        if _DEBUT_SUITE.match(q):
            indices.append(f"commence par « {bruts[0]} »")
        anaphores = [m for m in bruts if m in ANAPHORES]
        tournure = _TOURNURE.search(q.lower())
        if anaphores:
            indices.append(f"anaphore « {anaphores[0]} »")
        elif tournure:
            indices.append(f"tournure « {tournure.group(0)} »")

        # Langage : les motifs du pipeline d'abord (« en c », « c plus plus »), puis un alias isolé (« et c ? »).
        langage = detecter_langage(q)
        contenu = []
        # « cette fonction en java » : le nom de la tournure désigne la réponse précédente, pas un sujet.
        for m in nettoyer_mots(tokeniser(_TOURNURE.sub(" ", q.lower()))):
            if m in ALIAS_LANGAGES:
                langage = langage or ALIAS_LANGAGES[m]
            elif m not in MARQUEURS:
                contenu.append(m)
        if langage:
            indices.append(f"langage « {langage} »")
        veut_suivant = not contenu and not langage and any(m in SUIVANT for m in bruts)
        if veut_suivant:
            indices.append("demande une autre piste")

        contexte = self.derniere_question is not None
        fiche = self.derniere_fiche

        if veut_suivant:
            return Comprehension("autre_piste" if contexte else "sans_contexte", q, indices=indices)

        if not contenu and langage:                          # « et en java ? », « ça en C », « version c++ »
            if not contexte:
                return Comprehension("sans_contexte", q, langage, indices=indices)
            # Après « une autre ? », « ça » n'est plus la fiche que la question visait : on repart de son titre.
            base = self.derniere_question if self.piste == 0 else fiche.titre
            reformulee = f"{retirer_langage(base)} en {langage}"
            if fiche:
                resume = f"« ça » = {fiche.titre} [{fiche.langage}] → même sujet en {langage}"
                if langage == fiche.langage:
                    resume += " (c'est déjà la version affichée)"
                return Comprehension("langage", reformulee, langage, fiche.sujet, indices, resume)
            return Comprehension("langage", reformulee, langage, None, indices,
                                 f"même question que la précédente, en {langage}")

        if not contenu:                                      # « et ça ? », « pareil » … ou rien du tout
            if indices and contexte:
                return Comprehension("ambigu", q, indices=indices)
            if indices:
                return Comprehension("sans_contexte", q, indices=indices)
            return Comprehension("autonome", q, indices=indices)

        if langage:                                          # contenu + langage : question complète
            return Comprehension("autonome", q, langage, indices=indices)

        suite = bool(_DEBUT_SUITE.match(q) or anaphores or tournure)
        if suite and contexte and self.langage_contexte:     # « et le maximum ? » → « le maximum en c »
            lang = self.langage_contexte
            return Comprehension("sujet", f"{nettoyer_suite(q)} en {lang}", None, None, indices,
                                 f"nouveau sujet, langage repris de la réponse précédente : {lang}")
        return Comprehension("autonome", q, indices=indices)

    # ------------------------------------------------------------------ réponse
    def poser(self, question, methode="tfidf", langage=None, k=3, explication=False):
        """Comme Moteur.rechercher, mais en tenant compte de la réponse précédente."""
        comp = self.comprendre(question)

        trace = Trace(explication)
        trace.titre("Chapitre 13 — Contexte de conversation (mémoire du dialogue)")
        trace.ligne(f"Question tapée      : {question}")
        trace.ligne(f"Dernière réponse    : {self.description_contexte() or 'aucune (début de conversation)'}")
        trace.ligne(f"Indices de suite    : {', '.join(comp.indices) or 'aucun'}")
        trace.ligne(f"Interprétation      : {LIBELLES[comp.genre]}")
        if comp.question != question:
            trace.ligne(f"Question reformulée : {comp.question}")
        if comp.sujet:
            trace.ligne(f"Filtre sujet        : {comp.sujet} (« ça » = fiche {self.derniere_fiche.nom})")

        if comp.genre == "autre_piste":
            res = self._autre_piste()
        elif comp.genre == "ambigu":
            res = Resultat(question, methode, langage, message=(
                f"« ça » = {self.description_contexte()}. Que voulez-vous en faire ? "
                "Un autre langage (« et ça en java ? »), un autre sujet (« et le maximum ? ») "
                "ou une autre piste (« une autre ? »)."))
        elif comp.genre == "sans_contexte":
            res = Resultat(question, methode, langage, message=(
                "Je n'ai pas encore de contexte : posez d'abord une question complète "
                "(« comment trier une liste en java ? »), puis enchaînez avec « et en C ? »."))
        else:
            lang = comp.langage if comp.genre == "langage" else langage
            res = self.moteur.rechercher(comp.question, methode, lang, k, explication, sujet=comp.sujet)
            if comp.genre != "autonome":
                res.question_initiale = question
                res.contexte = comp.resume
            if comp.sujet and not res.classement:
                dispo = self.moteur.langages_du_sujet(comp.sujet)
                if comp.langage not in dispo:
                    res.avertissement = (f"La fiche « {self.derniere_fiche.titre} » n'existe pas en {comp.langage} "
                                         f"(disponible : {', '.join(dispo)}).")
            self._memoriser(res)

        if explication:
            res.trace = (trace.texte() + ("\n" + res.trace if res.trace else "")).strip()
        return res

    def _memoriser(self, res):
        self.derniere_question = res.question
        self.derniere_fiche = res.classement[0][0] if res.classement else None
        self.dernier_resultat = res
        self.piste = 0

    def _autre_piste(self):
        res = self.dernier_resultat
        if res is None or self.piste + 1 >= len(res.classement):
            return Resultat(res.question if res else "", res.methode if res else "", res.langage if res else None,
                            message="Je n'ai pas d'autre piste pour cette question "
                                    "(augmentez -k ou changez de /methode).")
        self.piste += 1
        self.derniere_fiche = res.classement[self.piste][0]
        return Resultat(res.question, res.methode, res.langage, res.classement[self.piste:],
                        contexte=f"piste n°{self.piste + 1} du classement pour « {res.question} »")
