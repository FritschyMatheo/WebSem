#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Chapitre 13 — Interface : donner vie au moteur.

    python chatbot.py                          boucle interactive (CLI)
    python chatbot.py "somme d'une liste en C" une question, une réponse
    python chatbot.py --web                    serveur Flask sur http://localhost:5000
    python chatbot.py --explique ...           trace de chaque étape du pipeline
    python chatbot.py --methode bm25 ...       autre méthode de scoring (voir --aide-methodes)
"""
import argparse
import sys

from moteur.pipeline import Moteur, METHODES, MethodeIndisponible, LANGAGES, ALIAS_LANGAGES

# Windows : forcer l'UTF-8 sur la sortie (accents, flèches, emoji).
for flux in (sys.stdout, sys.stderr):
    if hasattr(flux, "reconfigure"):
        flux.reconfigure(encoding="utf-8", errors="replace")

BANNIERE = """
╭──────────────────────────────────────────────────────────────╮
│  Chatbot d'aide à la programmation — Du Texte au Sens        │
│  Posez une question (« comment trier une liste en java ? »)  │
│  /aide pour les commandes, /quitter pour sortir              │
╰──────────────────────────────────────────────────────────────╯"""

AIDE = """Commandes :
  /aide                 cette aide
  /methodes             liste des méthodes de scoring et leur disponibilité
  /methode <nom>        changer de méthode (ex. /methode bm25)
  /langage <nom|auto>   forcer le langage (python, c, java, c++) ou revenir à la détection auto
  /explique             activer / désactiver la trace du pipeline
  /comparer <question>  poser la question avec toutes les méthodes et comparer les classements
  /sujets               liste des sujets couverts par le corpus
  /quitter              sortir"""


class Etat:
    def __init__(self, methode, langage, explique, k):
        self.methode = methode
        self.langage = langage      # None = détection automatique
        self.explique = explique
        self.k = k


# --------------------------------------------------------------------------- affichage
def afficher_resultat(res):
    if res.trace:
        print(res.trace)
        print()
    if not res.classement:
        print("🤖 Je n'ai rien trouvé pour cette question.")
        if res.avertissement:
            print("   " + res.avertissement)
        print("   Essayez /sujets pour voir ce que je connais, ou /methode pour changer d'approche.")
        return
    doc, score = res.classement[0]
    entete = f"méthode {res.methode}" + (f", langage {res.langage}" if res.langage else "") + f", score {score:.3f}"
    print(f"🤖 {doc.titre} [{doc.langage}]   ({entete})")
    print(f"   {doc.explication}")
    print("   " + "─" * 66)
    for ligne in doc.code.splitlines():
        print("   " + ligne)
    print("   " + "─" * 66)
    if len(res.classement) > 1:
        print("   Autres pistes : " + ", ".join(f"{d.nom} ({s:.3f})" for d, s in res.classement[1:]))
    if res.avertissement:
        print("   ⚠ " + res.avertissement)


def afficher_comparaison(moteur, question, etat):
    sorties = moteur.comparer(question, etat.langage, etat.k)
    print(f"\nComparaison des méthodes pour : {question}\n")
    largeur = max(len(m) for m in sorties)
    for methode, res in sorties.items():
        if isinstance(res, str):
            print(f"  {methode:<{largeur}}  indisponible ({res})")
            continue
        if not res.classement:
            print(f"  {methode:<{largeur}}  aucun résultat")
            continue
        print(f"  {methode:<{largeur}}  " + "  |  ".join(f"{d.nom} ({s:.3f})" for d, s in res.classement))


def afficher_methodes(moteur, etat):
    print("Méthodes de scoring (● = active) :")
    for nom, desc, dispo in moteur.methodes_disponibles():
        marque = "●" if nom == etat.methode else " "
        etat_lib = "" if dispo else "   [paquet manquant]"
        print(f"  {marque} {nom:<16} {desc}{etat_lib}")


def afficher_sujets(moteur):
    print("Sujets du corpus :")
    for titre, langages in moteur.sujets():
        print(f"  - {titre}  [{', '.join(langages)}]")


# --------------------------------------------------------------------------- CLI
def repondre(moteur, etat, question):
    try:
        res = moteur.rechercher(question, etat.methode, etat.langage, etat.k, etat.explique)
    except MethodeIndisponible as e:
        print(f"⚠ {e}")
        return
    afficher_resultat(res)


def traiter_commande(ligne, moteur, etat):
    """Renvoie False pour quitter."""
    commande, _, argument = ligne.partition(" ")
    commande = commande.lower()
    argument = argument.strip()
    if commande in ("/quitter", "/quit", "/exit", "/q"):
        return False
    if commande == "/aide":
        print(AIDE)
    elif commande == "/methodes":
        afficher_methodes(moteur, etat)
    elif commande == "/methode":
        if argument in METHODES:
            etat.methode = argument
            print(f"Méthode : {argument} — {METHODES[argument][0]}")
        else:
            print(f"Méthode inconnue. Choix : {', '.join(METHODES)}")
    elif commande == "/langage":
        if argument in ("", "auto", "aucun"):
            etat.langage = None
            print("Langage : détection automatique dans la question")
        elif argument.lower() in ALIAS_LANGAGES:
            etat.langage = ALIAS_LANGAGES[argument.lower()]
            print(f"Langage forcé : {etat.langage}")
        else:
            print(f"Langage inconnu. Choix : {', '.join(LANGAGES)}, auto")
    elif commande == "/explique":
        etat.explique = not etat.explique
        print("Mode explication : " + ("activé" if etat.explique else "désactivé"))
    elif commande == "/comparer":
        if argument:
            afficher_comparaison(moteur, argument, etat)
        else:
            print("Usage : /comparer <question>")
    elif commande == "/sujets":
        afficher_sujets(moteur)
    else:
        print("Commande inconnue. /aide pour la liste.")
    return True


def boucle_interactive(moteur, etat):
    print(BANNIERE)
    print(f"Corpus : {moteur.N} fiches ; méthode : {etat.methode} ; stemmer : {moteur.stemmer_nom}")
    while True:
        try:
            ligne = input("\nvous > ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not ligne:
            continue
        if ligne.startswith("/"):
            if not traiter_commande(ligne, moteur, etat):
                break
            continue
        repondre(moteur, etat, ligne)
    print("À bientôt.")


# --------------------------------------------------------------------------- Web (Flask)
PAGE = """<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Chatbot d'aide à la programmation</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; color: #222; }
  form { display: grid; grid-template-columns: 1fr auto auto auto auto; gap: .5rem; align-items: center; }
  input[type=text] { padding: .5rem; font-size: 1rem; }
  pre { background: #f4f4f4; padding: 1rem; overflow-x: auto; border-radius: 6px; }
  .reponse { border: 1px solid #ddd; border-radius: 8px; padding: 1rem; margin-top: 1.5rem; }
  .meta { color: #666; font-size: .9rem; }
  details { margin-top: 1rem; }
</style></head><body>
<h1>Chatbot d'aide à la programmation</h1>
<p class="meta">Moteur de recherche sémantique construit chapitre par chapitre (cours « Du Texte au Sens »).
{{ n }} fiches, {{ langages|join(', ') }}.</p>
<form method="get" action="/">
  <input type="text" name="q" value="{{ q }}" placeholder="Comment faire la somme d'une liste en C ?" autofocus>
  <select name="methode">{% for m, desc in methodes %}<option value="{{ m }}" {% if m == methode %}selected{% endif %}>{{ m }}</option>{% endfor %}</select>
  <select name="langage"><option value="">langage : auto</option>{% for l in langages %}<option value="{{ l }}" {% if l == langage %}selected{% endif %}>{{ l }}</option>{% endfor %}</select>
  <label><input type="checkbox" name="explique" value="1" {% if explique %}checked{% endif %}> expliquer</label>
  <button type="submit">Chercher</button>
</form>
{% if erreur %}<p class="reponse">⚠ {{ erreur }}</p>{% endif %}
{% if res %}
  {% if res.classement %}
    {% set doc, score = res.classement[0] %}
    <div class="reponse">
      <h2>{{ doc.titre }} <small>[{{ doc.langage }}]</small></h2>
      <p class="meta">méthode {{ res.methode }}{% if res.langage %}, langage {{ res.langage }}{% endif %}, score {{ '%.3f' % score }}</p>
      <p>{{ doc.explication }}</p>
      <pre>{{ doc.code }}</pre>
      {% if res.classement|length > 1 %}<p class="meta">Autres pistes :
        {% for d, s in res.classement[1:] %}{{ d.nom }} ({{ '%.3f' % s }}){% if not loop.last %}, {% endif %}{% endfor %}</p>{% endif %}
      {% if res.avertissement %}<p>⚠ {{ res.avertissement }}</p>{% endif %}
    </div>
  {% else %}
    <p class="reponse">Je n'ai rien trouvé pour cette question.{% if res.avertissement %} {{ res.avertissement }}{% endif %}</p>
  {% endif %}
  {% if res.trace %}<details open><summary>Explication : le pipeline étape par étape</summary><pre>{{ res.trace }}</pre></details>{% endif %}
{% endif %}
<p class="meta">API JSON (comme dans le cours) : <code>/rechercher?q=...&amp;methode=tfidf</code></p>
</body></html>"""


def lancer_web(moteur, etat, port):
    from flask import Flask, request, jsonify, render_template_string

    app = Flask(__name__)

    def parametres():
        q = request.args.get("q", "").strip()
        methode = request.args.get("methode") or etat.methode
        langage = request.args.get("langage") or None
        explique = request.args.get("explique") == "1"
        return q, methode, langage, explique

    @app.route("/")
    def accueil():
        q, methode, langage, explique = parametres()
        res, erreur = None, None
        if q:
            try:
                res = moteur.rechercher(q, methode, langage, etat.k, explique)
            except (MethodeIndisponible, ValueError) as e:
                erreur = str(e)
        return render_template_string(PAGE, q=q, methode=methode, langage=langage or "", explique=explique,
                                      res=res, erreur=erreur, n=moteur.N, langages=LANGAGES,
                                      methodes=[(m, d) for m, (d, _) in METHODES.items()])

    @app.route("/rechercher")
    def rechercher():
        """Le point d'entrée JSON du cours : liste [{document, score}] triée."""
        q, methode, langage, explique = parametres()
        try:
            res = moteur.rechercher(q, methode, langage, etat.k, explique)
        except (MethodeIndisponible, ValueError) as e:
            return jsonify({"erreur": str(e)}), 400
        resultats = [{"document": d.nom, "titre": d.titre, "langage": d.langage,
                      "score": round(float(s), 4), "explication": d.explication, "code": d.code}
                     for d, s in res.classement]
        return jsonify({"question": q, "methode": res.methode, "langage": res.langage,
                        "resultats": resultats, "trace": res.trace, "avertissement": res.avertissement})

    print(f"Serveur web sur http://localhost:{port}  (Ctrl+C pour arrêter)")
    app.run(host="127.0.0.1", port=port, debug=False)


# --------------------------------------------------------------------------- main
def main():
    parser = argparse.ArgumentParser(description="Chatbot d'aide à la programmation (recherche sémantique).")
    parser.add_argument("question", nargs="*", help="question à poser (sinon : mode interactif)")
    parser.add_argument("--methode", default="tfidf", choices=list(METHODES), help="méthode de scoring (défaut : tfidf)")
    parser.add_argument("--langage", default=None, help="forcer le langage : python, c, java, c++")
    parser.add_argument("--explique", action="store_true", help="afficher la trace de chaque étape du pipeline")
    parser.add_argument("--comparer", action="store_true", help="comparer toutes les méthodes sur la question")
    parser.add_argument("--web", action="store_true", help="lancer le serveur Flask")
    parser.add_argument("--port", type=int, default=5000)
    parser.add_argument("--corpus", default="corpus", help="dossier des fiches (défaut : corpus/)")
    parser.add_argument("--stemmer", default="cours", choices=["cours", "snowball"], help="stemmer (défaut : celui du cours)")
    parser.add_argument("-k", type=int, default=3, help="nombre de résultats (défaut : 3)")
    parser.add_argument("--aide-methodes", action="store_true", help="lister les méthodes et quitter")
    args = parser.parse_args()

    moteur = Moteur(args.corpus, args.stemmer)
    etat = Etat(args.methode, args.langage, args.explique, args.k)

    if args.aide_methodes:
        afficher_methodes(moteur, etat)
    elif args.web:
        lancer_web(moteur, etat, args.port)
    elif args.question:
        question = " ".join(args.question)
        if args.comparer:
            afficher_comparaison(moteur, question, etat)
        else:
            repondre(moteur, etat, question)
    else:
        boucle_interactive(moteur, etat)


if __name__ == "__main__":
    main()
