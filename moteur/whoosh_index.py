# -*- coding: utf-8 -*-
"""Chapitre 12 — Whoosh : le moteur de recherche en pur Python.

Whoosh fait tout seul ce que les chapitres 1 à 10 ont construit à la main :
analyse (tokenisation + stopwords + stemming), index inversé, scoring BM25F.

Le cours écrit l'index sur disque avec create_in("indexdir") ; ici on le garde
en mémoire (RamStorage) pour ne pas laisser de dossier derrière nous.
"""


def construire_index_whoosh(documents, stem_fn, stopwords):
    """Schéma + index + ajout des documents, comme dans le cours.

    StemmingAnalyzer reçoit NOTRE stemmer et NOS mots vides, pour que Whoosh
    normalise le texte comme le reste du pipeline (son stemmer par défaut est anglais).
    minsize=1 pour ne pas perdre le token « c ».
    """
    from whoosh.fields import Schema, TEXT, ID
    from whoosh.analysis import StemmingAnalyzer
    from whoosh.filedb.filestore import RamStorage

    analyseur = StemmingAnalyzer(stoplist=frozenset(stopwords), minsize=1, stemfn=stem_fn)

    # 1. Définir le schéma
    schema = Schema(
        titre=ID(stored=True),
        langage=ID(stored=True),
        contenu=TEXT(analyzer=analyseur),
    )

    # 2. Créer l'index (en mémoire) et y ajouter chaque fiche
    ix = RamStorage().create_index(schema)
    writer = ix.writer()
    for doc in documents:
        writer.add_document(titre=doc.nom, langage=doc.langage, contenu=doc.texte)
    writer.commit()
    return ix


def rechercher_whoosh(ix, question, limite=None):
    """3. Chercher : QueryParser sur le champ contenu, puis searcher.search().

    OrGroup : une question en langage naturel doit matcher si AU MOINS un mot est présent
    (le parseur par défaut exige tous les mots, comme une recherche ET).
    Renvoie (requête analysée, [(nom_doc, score), ...]).
    """
    from whoosh.qparser import QueryParser, OrGroup
    from whoosh.query import Every

    texte = question.replace(":", " ").replace('"', " ")
    with ix.searcher() as s:
        parser = QueryParser("contenu", ix.schema, group=OrGroup)
        try:
            q = parser.parse(texte)
        except Exception:
            q = Every()
        results = s.search(q, limit=limite)
        return str(q), [(r["titre"], float(r.score)) for r in results]
