# -*- coding: utf-8 -*-
"""Chapitre 11 — Doc2Vec : des phrases dans l'espace.

Doc2Vec (Mikolov & Le, 2014) apprend un vecteur par document en même temps
que les vecteurs de mots. On peut alors chercher avec une phrase entière :
infer_vector(phrase) puis dv.most_similar(...).

La version « à la main » du même principe est la moyenne des embeddings
de mots (chapitre 9, « application magique ») : voir embeddings.vecteur_moyen.
"""


def entrainer_doc2vec(docs_tokenises, noms, dim=50, fenetre=3, epochs=40, seed=42):
    """Code du cours : TaggedDocument(doc, [tag]) puis Doc2Vec(vector_size=50, window=3, min_count=1, epochs=40)."""
    from gensim.models.doc2vec import Doc2Vec, TaggedDocument

    docs_etiquettes = [
        TaggedDocument(doc, [nom])
        for doc, nom in zip(docs_tokenises, noms)
    ]
    return Doc2Vec(docs_etiquettes, vector_size=dim, window=fenetre, min_count=1,
                   epochs=epochs, seed=seed, workers=1)


def rechercher_doc2vec(modele, tokens, k=None):
    """Inférer le vecteur d'une nouvelle phrase, puis trouver les documents les plus proches."""
    vq = modele.infer_vector(tokens)
    similaires = modele.dv.most_similar([vq], topn=k or len(modele.dv))
    return vq, similaires
