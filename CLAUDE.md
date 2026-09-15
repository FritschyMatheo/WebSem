# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A school exercise (semantic web course) : a "programming help chatbot" that answers "comment faire la somme d'une liste en C ?" with the matching code fiche. It deliberately re-implements the course "Du Texte au Sens" (https://semantic.lambda-flow.fr/cours_web_semantique.html) chapter by chapter, each step both "à la main" (course code, same function names) and with a library. **Do not look at other pages of that site** — the user asked to use only that one page. Code, comments, identifiers and user-facing text are in French; keep it that way.

## Commands

```bash
.venv\Scripts\activate                                   # venv already exists (Python 3.10, Windows)
pip install -r requirements.txt                          # all libs are optional except numpy for word2vec
python -m nltk.downloader punkt_tab stopwords            # nltk data (only for the trace comparison)

python chatbot.py                                        # interactive REPL
python chatbot.py "comment trier une liste en java"      # one-shot answer
python chatbot.py --explique "..."                       # full pipeline trace
python chatbot.py --comparer "..."                       # all 9 methods side by side (trains gensim/skipgram: ~2 min on 172 fiches, the numpy skip-gram alone is ~100 s)
python chatbot.py --methode bm25 --stemmer snowball "..."
python chatbot.py --web --port 5000                      # Flask: HTML at / and JSON at /rechercher?q=...&methode=...
python chatbot.py --aide-methodes                        # lists methods and whether their package is installed

python outils/generer_corpus.py                          # REGENERATES corpus/*.txt from SUJETS (overwrites edits)
```

There is no test suite or linter. To sanity-check ranking after a change, run `--comparer` on a few questions; a good regression question is `"sauvegarder du texte dans un fichier"` (tfidf → lecture, bm25 → écriture, by design). To check the conversation memory, pipe a script into the REPL:

```bash
printf '%s\n' "quel code fait la somme d'une liste ?" "et en C ?" "et ça en java ?" "et le maximum ?" "une autre ?" "/quitter" | PYTHONIOENCODING=utf-8 python chatbot.py
```

Console output is forced to UTF-8 in `chatbot.py`; when piping output in a shell here, set `PYTHONIOENCODING=utf-8`.

## Architecture

**Data flow** (`moteur/pipeline.py`, class `Moteur`):

```
corpus/*.txt ─lire_fiche─► Document ─.texte─► pretraiter() ─► docs_tokenises
                                                              ├─ index inversé (chap. 2)
                                                              ├─ vocabulaire/tf/df/idf + vecs_docs (chap. 5/10)
                                                              └─ lazy models via _charger(): sklearn, rank_bm25,
                                                                 skipgram, gensim w2v/d2v, whoosh
question ─► _analyser_question (tokeniser → nettoyer_mots → stem) ─► _scores_<methode>() ─► dict doc_id→score
         ─► language filter ─► drop score<=0 (except embeddings) ─► sort ─► Resultat(classement, trace)
```

- **Conversation (REPL memory)** : `moteur/conversation.py`, class `Conversation`, wraps the `Moteur`; the CLI (`repondre`, one-shot and REPL) goes through `Conversation.poser()`, the web stays stateless. `comprendre()` classifies each input (`autonome`, `langage`, `sujet`, `autre_piste`, `ambigu`, `sans_contexte`) from raw tokens: leading `et`, anaphora (`ANAPHORES`, `_TOURNURE`), a language alias with no other content, `SUIVANT` words. It then *rewrites* a full question (`retirer_langage(previous) + " en X"` or `nettoyer_suite(q) + " en <langage du contexte>"`) and calls `Moteur.rechercher(..., sujet=...)`: `sujet` is a post-filter on `Document.sujet` (file name minus `_python/_c/_java/_cpp`), so « ça » = the last fiche is enforced structurally, not by scoring. Context = `derniere_fiche` (what « ça » means, also moved by « une autre ? »), `derniere_question` (as searched, already rewritten). `MARQUEURS` are words ignored when deciding whether an input brings a new subject; don't put real subject words there (`fonction`, `convertir`, `sinon` are corpus subjects or keywords). New `Resultat` fields: `question_initiale`, `contexte` (shown as `↪` lines), `message` (direct reply, no search). The chapter 13 trace block is prepended to `res.trace`.
- `pretraiter()` is the single normalisation used for both documents and queries; anything that changes tokenisation or stemming changes the index, so the Moteur must be rebuilt (it is built once per process).
- `Document.texte` indexes title + question + mots-clés + explication + "langage X". **The code block is not indexed** on purpose.
- **Adding a scoring method** = add an entry to `METHODES` (name → (description, pip package or None)), implement `_scores_<name>` on `Moteur` (dashes become underscores), and add the name to `METHODES_EMBEDDINGS` if its scores are cosine-like (they are not filtered on `> 0` and trigger the "score faible" warning under 0.3). Lazy/expensive models go through `_charger(cle, fabrique, message)`.
- **Trace / mode explication** : `Trace` is a no-op unless `explication=True`; each `_scores_*` is expected to write its chapter's details into it (`titre`, `ligne`, `tableau`). Keep chapter numbers in the titles — that mapping to the course is the point of the exercise.
- **Language** : `detecter_langage()` uses regexes on the raw question; bare `c` only counts after "en / langage / version / avec / pour / du / le" so that `c'est` or `code c` do not filter. The filter is a post-filter on `Document.langage`, language words stay in the query on purpose (they boost the right fiche).
- **Boolean method** : builds an expression from the question (`construire_expression` inserts `et` between adjacent terms, keeps explicit `et`/`ou`/parentheses), falls back to `ou` when the `et` query is empty. Scores are all 1.0 — no ranking, as in the course.
- **Whoosh** uses `RamStorage` (course uses `create_in("indexdir")`) and is fed our own stemmer + stopwords via `StemmingAnalyzer(stemfn=..., stoplist=..., minsize=1)`; `minsize=1` matters for the token `c`.
- Course fidelity : functions named as in the course (`tokeniser`, `nettoyer_mots`, `stem`, `evaluer_requete`, `bm25_score`, `cosinus`, `vecteur_requete`, `SkipGram`) are kept as close to the course text as possible, including its quirks (duplicate `"aient"` suffix). Deviations are commented in place; prefer adding a new function over rewriting a course one.

**Corpus** : one file per sujet × langage (`somme_python.txt`, `somme_cpp.txt`, …), 4 languages (python, c, java, c++ → file suffix `cpp`). Fiches are parsed by `lire_fiche` as `Clé : valeur` lines until a `Code :` line, then everything after is code. The source of truth is the `SUJETS` list in `outils/generer_corpus.py` (code snippets are raw strings; `notes` per language get appended to the shared `explication`). Edit there and regenerate rather than editing `corpus/*.txt` by hand.

**Stopwords** (`moteur/tokenisation.py`) = the course's 12 words + a question-oriented French list. Words like `a`, `est`, `code`, `faire` are stopwords; language names are not. Elisions (`l'`, `d'`, `qu'`, `c'`) are stripped before splitting, and edge punctuation is stripped except `+`/`#` (so `c++` survives).
