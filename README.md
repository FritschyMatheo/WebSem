# Chatbot d'aide à la programmation — recherche sémantique

Exercice de web sémantique : un chatbot qui répond à « comment faire la somme d'une liste en C ? »
par la fiche de code correspondante, en suivant **chapitre par chapitre** le cours
« Du Texte au Sens » (https://semantic.lambda-flow.fr/cours_web_semantique.html).

Chaque étape existe en deux versions, comme dans le cours : **à la main** (pour comprendre)
et **avec une bibliothèque** (pour être efficace). Le mode `--explique` affiche ce que fait
chaque chapitre sur la question posée.

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows   (Linux/macOS : source .venv/bin/activate)
pip install -r requirements.txt
python -m nltk.downloader punkt_tab stopwords
```

Les bibliothèques sont optionnelles : sans elles, les méthodes « à la main »
(`booleen`, `tfidf`, `bm25`) fonctionnent quand même. Seul `word2vec` demande numpy.

## Utilisation

```bash
python chatbot.py                                        # boucle interactive
python chatbot.py "comment inverser une chaîne en java"  # une question, une réponse
python chatbot.py --explique "trier une liste en c++"    # avec la trace du pipeline
python chatbot.py --methode bm25 "lire un fichier"       # autre méthode de scoring
python chatbot.py --comparer "supprimer les doublons"    # toutes les méthodes côte à côte
python chatbot.py --web                                  # http://localhost:5000
python chatbot.py --aide-methodes                        # méthodes disponibles
```

Commandes dans la boucle interactive : `/methode <nom>`, `/methodes`, `/langage <python|c|java|c++|auto>`,
`/explique`, `/comparer <question>`, `/sujets`, `/contexte`, `/oublier`, `/aide`, `/quitter`.

Le langage est détecté dans la question (« en C », « en python », « c++ »). Sans mention, le chatbot
répond dans le langage dont la fiche a le meilleur score.

## Conversation : « et ça en java ? »

La boucle interactive (read-eval-print loop) se souvient de sa dernière réponse. On peut donc enchaîner :

```
vous > quel code fait la somme d'une liste ?
🤖 Somme des éléments d'une liste [c++]   (méthode tfidf, score 0.443)
vous > et en C ?
   ↪ « ça » = Somme des éléments d'une liste [c++] → même sujet en c
   ↪ question reformulée : « quel code fait la somme d'une liste en c »
🤖 Somme des éléments d'une liste [c]   (méthode tfidf, langage c, score 0.423)
vous > et le maximum ?
   ↪ nouveau sujet, langage repris de la réponse précédente : c
🤖 Maximum d'une liste [c]
vous > une autre ?
   ↪ piste n°2 du classement pour « le maximum en c »
```

Formes comprises : « et en java ? », « et ça en C ? », « pareil en python », « la même chose en c++ »,
« cette fonction en java », « et le maximum ? » (nouveau sujet, même langage), « une autre ? » / « la suivante »
(piste suivante du dernier classement). « Et ça ? » tout seul fait demander une précision.

Le mécanisme (`moteur/conversation.py`, chapitre 13) est fait à la main : on repère les indices de suite
(« et » en tête, une anaphore comme « ça », ou une question réduite à un nom de langage), on décide ce qui est
nouveau (langage ? sujet ?) et ce qui est repris, puis on **réécrit une question complète** que le moteur
traite comme n'importe quelle autre. « ça » devient en plus un filtre sur le sujet de la dernière fiche,
exactement comme le langage est un filtre sur `Document.langage`. Le mode `--explique` (ou `/explique`)
montre cette étape en tête de trace. `/contexte` affiche ce que désigne « ça », `/oublier` repart de zéro.
La page web et l'API JSON restent sans état : chaque requête est une question complète.

## Correspondance cours ↔ code

| Chapitre du cours | Module | À la main | Avec bibliothèque |
|---|---|---|---|
| 0. Approche naïve | `moteur/chargement.py` | `os.listdir` + lecture + index naïf `mot → fichiers` | — |
| 1. Tokenisation | `moteur/tokenisation.py` | `lower().split()` + mots vides | `nltk.word_tokenize` + `stopwords` |
| 2. Index inversé | `moteur/index_inverse.py` | `mot → [doc_id]` + delta encoding | — |
| 3. Recherche booléenne | `moteur/booleen.py` | parseur ET / OU / parenthèses | — |
| 4. Stemming | `moteur/stemming.py` | Porter simplifié du cours | `snowballstemmer` |
| 5. TF-IDF | `moteur/tfidf.py` | `Counter` + `math.log` | `TfidfVectorizer` |
| 6. BM25 | `moteur/bm25.py` | formule BM25 | `rank_bm25.BM25Okapi` |
| 7-8. Embeddings, Skip-gram | `moteur/embeddings.py` | classe `SkipGram` (numpy) | `gensim.Word2Vec` |
| 9. Similarité cosinus | `moteur/similarite.py` | `cosinus(v1, v2)` | `cosine_similarity` |
| 10. Ranking | `moteur/ranking.py` | vecteur requête + tri | `transform` + `cosine_similarity` |
| 11. Doc2Vec | `moteur/doc2vec.py` | (moyenne des embeddings, chap. 9) | `gensim.Doc2Vec` |
| 12. Whoosh | `moteur/whoosh_index.py` | — | `whoosh` (schéma, index, `QueryParser`) |
| 13. Interface | `chatbot.py` | CLI interactive (REPL) | serveur Flask + JSON `/rechercher` |
| 13. Interface (dialogue) | `moteur/conversation.py` | mémoire de la dernière réponse : « et ça en java ? » | — |
| Assemblage | `moteur/pipeline.py` | classe `Moteur`, méthodes de scoring, trace « explication » | |

Méthodes de scoring sélectionnables : `booleen`, `tfidf` (défaut), `tfidf-sklearn`, `bm25`, `bm25-lib`,
`word2vec`, `word2vec-gensim`, `doc2vec`, `whoosh`.

## Le corpus

`corpus/` contient une fiche par **sujet × langage** (43 sujets × Python, C, Java, C++ = 172 fichiers) :
les bases du langage (afficher, variables, saisie clavier, conditions, boucles for / while / imbriquées,
break et continue, fonctions, récursivité, tableaux, dictionnaires, switch, opérateurs, concaténation,
commentaires, structures et classes, gestion des erreurs) et des petits algorithmes classiques
(somme, moyenne, tri, recherche, PGCD, palindrome, fichiers…).
Format d'une fiche, par exemple `corpus/somme_c.txt` :

```
Titre : Somme des éléments d'une liste
Langage : c
Question : Comment faire la somme des nombres d'une liste ?
Mots-clés : somme, additionner, addition, total, cumul, sum, liste, tableau, nombres, ajouter
Explication : On parcourt la liste et on ajoute chaque élément à un accumulateur...
Code :
#include <stdio.h>
...
```

Le moteur indexe le titre, la question, les mots-clés, l'explication et le langage (pas le code).
Pour ajouter un sujet : compléter `SUJETS` dans `outils/generer_corpus.py` puis relancer
`python outils/generer_corpus.py` (ou écrire une fiche à la main dans `corpus/`).

## Ce que montre le mode explication

Pour une question donnée, la trace affiche dans l'ordre : les tokens bruts et les mots vides
retirés (avec la version nltk en regard), le stem de chaque mot (stemmer du cours et snowball
côte à côte), le langage détecté, la comparaison index naïf / index inversé, puis le détail
du scoring de la méthode choisie (poids TF-IDF, contributions BM25, voisins dans l'espace
des embeddings, requête analysée par Whoosh…) et enfin le classement.

## À essayer pour la présentation

```bash
python chatbot.py --comparer "sauvegarder du texte dans un fichier"
```

TF-IDF répond « lire un fichier » (la fiche lecture répète beaucoup le mot « fichier »),
BM25 répond « écrire dans un fichier » : c'est exactement l'effet de saturation du chapitre 6.
Avec `--explique`, la comparaison index naïf / index inversé montre aussi que « pgcd »
n'est trouvé par aucun fichier en naïf (« PGCD », « pgcd, ») mais par quatre après normalisation.

## Limites connues

- Le corpus est minuscule (172 fiches) : les embeddings entraînés dessus (`word2vec`, `doc2vec`)
  sont peu fiables, ce qui est en soi une bonne illustration du cours. TF-IDF et BM25 sont les
  méthodes les plus robustes ici.
- Le stemmer du cours est volontairement rudimentaire (« doublons » → « doubl », « doublon » → « doublon ») ;
  `--stemmer snowball` donne de meilleurs regroupements.
