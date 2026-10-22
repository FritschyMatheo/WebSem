#q2
def read(filename):
    with open(filename, "r") as f:
        return f.read()
text = read("tp1.txt")
#print(read("tp1.txt"))

#q3
def clean(text):
    text = text.lower()
    text = text.split('.')[0]
    text = text.split(' ')
    text = [mot for mot in text if mot not in ['et','les']]
    text = [mot[:-1] if mot[-1]=='s' else mot for mot in text]
    return text

#q4
mots=clean(text)
#print(mots)

def to_onto(mots):
    return [mots[3*i:3*(i+1)] for i in range(len(mots)//3)]

#q5
onto = to_onto(mots)
#print(onto)

def prefixe(onto, prefixe):
    return [[prefixe+terme for terme in triplet] for triplet in onto]

prefixed_onto = prefixe(onto, ":")
#print(prefixed_onto)

#q6
def remplace(onto, prefixe, url):
    return [[url+terme[len(prefixe):] for terme in triplet] for triplet in onto]

url=remplace(prefixed_onto, ":", "http://localhost:8080/")
#print(url)

#q7
def unparse_nt(onto):
        return "\n".join(f"<{sujet}> <{prop}> <{valeur}>." for sujet, prop, valeur in onto)

def write(filename, texte):
    with open(filename, "w") as f:
        f.write(texte)

unparsed_url = unparse_nt(url)
write("tp1.nt", unparsed_url)

#q8
delta = [[":Personne", "rdf:type", "owl:Class"],
         [":Joueur", "rdf:type", "owl:Class"],
         [":Amoureux", "rdf:type", "owl:Class"],
         [":joueur", "rdf:type", ":Joueur"]]
prefixed_onto += delta
#print(prefixed_onto)

#q9
requete_1 = [triplet[0] for triplet in prefixed_onto if triplet[1] == ":aime"]
#print(requete_1)

#q10
inference_1 = [[sujet, "rdf:type", ":Personne"] for sujet in requete_1]
prefixed_onto += inference_1
#print(prefixed_onto)

#q11
def personnes_connues(onto):
    return [triplet[0] for triplet in onto if triplet[2] == ":Personne" and triplet[1] == "rdf:type"]
#print(personnes_connues(prefixed_onto))

#q12
inference_2 = [[sujet, "rdf:type", ":Joueur"] for sujet, prop, valeur in prefixed_onto if prop == ":aime" and valeur == ":jouer"]
prefixed_onto += inference_2
#print(inference_2)

#print(prefixed_onto)

#q13
inference_3 = [[triplet[2], "rdfs:subclass", ":Personne"] for triplet in prefixed_onto if triplet[2] != ":Personne" and triplet[2] != "owl:Class" and triplet[1] == "rdf:type"]
prefixed_onto += inference_3
#print(inference_3)

#q14
def sousClasses(onto):
    return [s for s,v,o in onto if v == "rdfs:subclass" and o == ":Personne"]

#print(sousClasses(prefixed_onto))
#print(prefixed_onto)

#q15
inference_4 = [[s, "rdf:type", ":Amoureux"] for s,v,o in prefixed_onto if v == ":aime" for s2, v2, o2 in prefixed_onto if s2 == o and v2 == "rdf:type" and o2 in [":Personne"] + sousClasses(prefixed_onto)]
print(inference_4)
prefixed_onto += inference_4
print(prefixed_onto)

#q16
def welcome(onto):
    liens = "".join(f'<li><a href="http://localhost:8080/{p[1:]}">{p[1:]}</a></li>' for p in personnes_connues(onto))
    return f"<html><body><ul>{liens}</ul></body></html>"

print(welcome(prefixed_onto))

#q17 NON TERMINEE
def page(p, onto):
    categories = "".join(f"<li>{o[1:]}</li>" for s, v, o in onto if s == p and v == "rdf:type")
    return f"<html><body><h1>{p[1:]}</h1><ul>{categories}</ul></body></html>"
print(page(":alice", prefixed_onto))
print(page(":bob", prefixed_onto))