# -*- coding: utf-8 -*-
"""Moteur de recherche sémantique : un module par chapitre du cours « Du Texte au Sens ».

    chargement.py      chap. 0   lister / lire / découper (os.listdir + split)
    tokenisation.py    chap. 1   tokeniser + mots vides (à la main, puis nltk)
    index_inverse.py   chap. 2   index inversé + compression delta
    booleen.py         chap. 3   parseur ET / OU / parenthèses
    stemming.py        chap. 4   stemmer « Porter simplifié » du cours, puis snowball
    tfidf.py           chap. 5   TF-IDF à la main, puis sklearn
    bm25.py            chap. 6   BM25 à la main, puis rank_bm25
    embeddings.py      chap. 7-8 Skip-gram à la main (numpy), puis gensim Word2Vec
    similarite.py      chap. 9   similarité cosinus à la main, puis sklearn
    ranking.py         chap. 10  classement par score
    doc2vec.py         chap. 11  gensim Doc2Vec
    whoosh_index.py    chap. 12  moteur Whoosh
    conversation.py    chap. 13  mémoire de dialogue : « et ça en java ? », « et le maximum ? »
    pipeline.py        assemble le tout (classe Moteur) et produit la trace « explication »
"""
