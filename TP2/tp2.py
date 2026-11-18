# TP2
import subprocess

def afficherDic(d):
    for cle, valeur in d.items():
        print(f"{cle} : {valeur}")

def read(filename):
    with open(filename, "r") as f:
        return f.read()

def write(filename, texte):
    with open(filename, "w") as f:
        f.write(texte)

def parse_nt(nt):
        return [
        [url.split('/')[3].split('>')[0] for url in ligne.split(' ')]
        for ligne in nt.split('\n')
    ]

def unparse_dot(onto):
    return "digraph {\n" + "\n".join(f"{sujet}->{valeur} [label=\"{prop}\"];" for sujet, prop, valeur in onto) + "\n}"

# 1
dic={}
dic["var"] = 1

def inc(dic):
    dic["var"] += 1
    return dic["var"]

def var(dic):
    return "V" + str(dic["var"])

def compiler(fichier):
    subprocess.run(["dot", "-o", fichier.split('.')[0] + ".png", "-Tpng", fichier])

#2/3/4/5/6/7
def interpret(cmd):
    global dic
    global stack
    mots=cmd.split(' ')
    if(mots[0] == "declare"):
        dic[var(dic)] = mots[1]
        print(f"Mémorisé dans {var(dic)} ({mots[1]})")
        inc(dic)
        stack.pop()
    elif(mots[0] == "charge"):
        fichier = dic[mots[1]] if mots[1] in dic else mots[1]
        dic[var(dic)] = read(fichier)
        print(f"Chargé dans {var(dic)} ({fichier})")
        inc(dic)
        stack.pop()
    elif(mots[0] == "parse"):
        if mots[1] == "nt":
            texte = dic[mots[2]] if mots[2] in dic else read(mots[2])
            dic[var(dic)] = parse_nt(texte)
            print(f"Parsé dans {var(dic)} (nt)")
            inc(dic)
            stack.pop()
        else:
            print("Je ne sais pas.")
            stack.pop()
    elif(mots[0] == "affiche"):
        print(dic[mots[1]])
        stack.pop()
    elif(mots[0] == "unparse"):
        if mots[1] == "dot":
            dic[var(dic)] = unparse_dot(dic[mots[2]])
            print(f"Unparsé dans {var(dic)} (dot)")
            inc(dic)
            stack.pop()
    elif(mots[0] == "sauvegarde"):
        filename = dic[mots[2]]
        content = dic[mots[1]]
        write(filename, content)
        stack.pop()
    elif(mots[0] == "compile"):
        fichier = dic[mots[1]] if mots[1] in dic else mots[1]
        compiler(fichier)
        stack.pop()
        print(f"Compilé ({fichier})")
    elif(mots[0] == "convertir"):
        if mots[1] == "dot":
            entree = mots[2]
            sortie = entree.split('.')[0] + ".dot"
            n = dic["var"]
            actions = [
                f"declare {entree}",
                f"declare {sortie}",
                f"charge V{n}",
                f"parse nt V{n+2}",
                f"unparse dot V{n+3}",
                f"sauvegarde V{n+4} V{n+1}",
                f"compile V{n+1}"
            ]
            stack.pop()
            stack.extend(reversed(actions))
            print(f"Conversion de {entree} vers {sortie} empilée")
        else:
            print("Je ne sais pas.")
            stack.pop()
    elif(mots[0] == "invite"):
        interpret(input(">>> "))
    else:
        print("Je ne sais pas.")

"""
# Tests manuels
interpret("Test")
interpret("declare Personne")
#afficherDic(dic)

interpret("charge tp1.nt")
#afficherDic(dic)

interpret("parse nt tp1.nt")
#afficherDic(dic)

interpret("affiche V3")

interpret("unparse dot V3")
interpret("affiche V4")

interpret("declare tp2.dot")
afficherDic(dic)
interpret("sauvegarde V4 V5")

interpret("compile tp2.dot")
"""

"""def execute_script(script):
    for cmd in script.splitlines():
        interpret(cmd)

execute_script(read("tp2.txt"))"""

interpret("invite")

def reason():
    while stack:
        cmd = stack[-1]          
        interpret(cmd)

stack = ["invite"]