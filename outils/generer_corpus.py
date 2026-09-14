# -*- coding: utf-8 -*-
"""Génère les fiches du dossier corpus/ (une fiche = un sujet × un langage).

Chaque fiche est un fichier texte structuré :

    Titre : ...
    Langage : python | c | java | c++
    Question : ...
    Mots-clés : ...
    Explication : ...
    Code :
    <le code, jusqu'à la fin du fichier>

Pour ajouter un sujet : ajouter une entrée dans SUJETS puis relancer
    python outils/generer_corpus.py
"""
import os

DOSSIER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "corpus")

LANGAGES = {"python": "python", "c": "c", "java": "java", "c++": "cpp"}  # nom → suffixe de fichier

SUJETS = [
    # ------------------------------------------------------------------ 1
    {
        "id": "somme",
        "titre": "Somme des éléments d'une liste",
        "question": "Comment faire la somme des nombres d'une liste ?",
        "mots_cles": "somme, additionner, addition, total, cumul, sum, liste, tableau, nombres, ajouter",
        "explication": "On parcourt la liste et on ajoute chaque élément à un accumulateur initialisé à zéro ; à la fin, l'accumulateur contient le total.",
        "notes": {
            "python": "Python fournit aussi la fonction intégrée sum().",
            "c": "En C, il faut passer la taille du tableau en paramètre car un tableau ne connaît pas sa longueur.",
            "java": "La boucle for-each (for (int x : tableau)) évite de manipuler les indices.",
            "c++": "std::accumulate de <numeric> fait la même chose en une ligne.",
        },
        "code": {
            "python": r'''def somme(liste):
    total = 0
    for x in liste:
        total += x
    return total

print(somme([1, 2, 3, 4]))  # 10
# Variante : print(sum([1, 2, 3, 4]))''',
            "c": r'''#include <stdio.h>

int somme(int tableau[], int taille) {
    int total = 0;
    for (int i = 0; i < taille; i++) {
        total += tableau[i];
    }
    return total;
}

int main(void) {
    int t[] = {1, 2, 3, 4};
    printf("%d\n", somme(t, 4));  /* 10 */
    return 0;
}''',
            "java": r'''public class Somme {
    static int somme(int[] tableau) {
        int total = 0;
        for (int x : tableau) {
            total += x;
        }
        return total;
    }

    public static void main(String[] args) {
        System.out.println(somme(new int[]{1, 2, 3, 4})); // 10
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>
#include <numeric>

int somme(const std::vector<int>& v) {
    int total = 0;
    for (int x : v) {
        total += x;
    }
    return total;
}

int main() {
    std::vector<int> v = {1, 2, 3, 4};
    std::cout << somme(v) << std::endl;                           // 10
    std::cout << std::accumulate(v.begin(), v.end(), 0) << "\n";  // variante
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 2
    {
        "id": "produit",
        "titre": "Produit des éléments d'une liste",
        "question": "Comment calculer le produit des nombres d'une liste ?",
        "mots_cles": "produit, multiplier, multiplication, fois, product, liste, tableau, nombres",
        "explication": "On parcourt la liste et on multiplie un accumulateur initialisé à un par chaque élément ; le résultat est le produit de tous les éléments.",
        "notes": {
            "python": "Le module math fournit math.prod() depuis Python 3.8.",
            "c": "On utilise un long pour limiter le risque de dépassement de capacité.",
            "java": "On utilise un long pour limiter le risque de dépassement de capacité.",
            "c++": "std::accumulate avec std::multiplies<int>() est une variante possible.",
        },
        "code": {
            "python": r'''def produit(liste):
    resultat = 1
    for x in liste:
        resultat *= x
    return resultat

print(produit([1, 2, 3, 4]))  # 24
# Variante : import math ; math.prod([1, 2, 3, 4])''',
            "c": r'''#include <stdio.h>

long produit(int tableau[], int taille) {
    long resultat = 1;
    for (int i = 0; i < taille; i++) {
        resultat *= tableau[i];
    }
    return resultat;
}

int main(void) {
    int t[] = {1, 2, 3, 4};
    printf("%ld\n", produit(t, 4));  /* 24 */
    return 0;
}''',
            "java": r'''public class Produit {
    static long produit(int[] tableau) {
        long resultat = 1;
        for (int x : tableau) {
            resultat *= x;
        }
        return resultat;
    }

    public static void main(String[] args) {
        System.out.println(produit(new int[]{1, 2, 3, 4})); // 24
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>

long produit(const std::vector<int>& v) {
    long resultat = 1;
    for (int x : v) {
        resultat *= x;
    }
    return resultat;
}

int main() {
    std::vector<int> v = {1, 2, 3, 4};
    std::cout << produit(v) << std::endl;  // 24
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 3
    {
        "id": "moyenne",
        "titre": "Moyenne des éléments d'une liste",
        "question": "Comment calculer la moyenne d'une liste de nombres ?",
        "mots_cles": "moyenne, average, mean, somme divisée, liste, tableau, nombres, statistique",
        "explication": "La moyenne est la somme des éléments divisée par leur nombre ; il faut penser au cas de la liste vide pour éviter une division par zéro.",
        "notes": {
            "python": "Le module statistics fournit statistics.mean().",
            "c": "On calcule dans un double pour obtenir une division réelle et non entière.",
            "java": "On calcule dans un double pour obtenir une division réelle et non entière.",
            "c++": "On calcule dans un double pour obtenir une division réelle et non entière.",
        },
        "code": {
            "python": r'''def moyenne(liste):
    if not liste:
        return 0.0
    return sum(liste) / len(liste)

print(moyenne([2, 4, 6]))  # 4.0
# Variante : import statistics ; statistics.mean([2, 4, 6])''',
            "c": r'''#include <stdio.h>

double moyenne(int tableau[], int taille) {
    if (taille == 0) return 0.0;
    double total = 0;
    for (int i = 0; i < taille; i++) {
        total += tableau[i];
    }
    return total / taille;
}

int main(void) {
    int t[] = {2, 4, 6};
    printf("%.2f\n", moyenne(t, 3));  /* 4.00 */
    return 0;
}''',
            "java": r'''public class Moyenne {
    static double moyenne(int[] tableau) {
        if (tableau.length == 0) return 0.0;
        double total = 0;
        for (int x : tableau) {
            total += x;
        }
        return total / tableau.length;
    }

    public static void main(String[] args) {
        System.out.println(moyenne(new int[]{2, 4, 6})); // 4.0
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>

double moyenne(const std::vector<int>& v) {
    if (v.empty()) return 0.0;
    double total = 0;
    for (int x : v) {
        total += x;
    }
    return total / v.size();
}

int main() {
    std::vector<int> v = {2, 4, 6};
    std::cout << moyenne(v) << std::endl;  // 4
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 4
    {
        "id": "maximum",
        "titre": "Maximum d'une liste",
        "question": "Comment trouver le plus grand élément d'une liste ?",
        "mots_cles": "maximum, max, plus grand, valeur maximale, plus élevé, liste, tableau, nombres",
        "explication": "On suppose que le premier élément est le plus grand, puis on parcourt le reste de la liste en remplaçant ce candidat dès qu'on trouve un élément plus grand.",
        "notes": {
            "python": "La fonction intégrée max() fait la même chose.",
            "c": "Le tableau doit contenir au moins un élément.",
            "java": "Le tableau doit contenir au moins un élément.",
            "c++": "std::max_element de <algorithm> renvoie un itérateur vers le plus grand élément.",
        },
        "code": {
            "python": r'''def maximum(liste):
    plus_grand = liste[0]
    for x in liste[1:]:
        if x > plus_grand:
            plus_grand = x
    return plus_grand

print(maximum([3, 9, 2, 7]))  # 9
# Variante : print(max([3, 9, 2, 7]))''',
            "c": r'''#include <stdio.h>

int maximum(int tableau[], int taille) {
    int plus_grand = tableau[0];
    for (int i = 1; i < taille; i++) {
        if (tableau[i] > plus_grand) {
            plus_grand = tableau[i];
        }
    }
    return plus_grand;
}

int main(void) {
    int t[] = {3, 9, 2, 7};
    printf("%d\n", maximum(t, 4));  /* 9 */
    return 0;
}''',
            "java": r'''public class Maximum {
    static int maximum(int[] tableau) {
        int plusGrand = tableau[0];
        for (int i = 1; i < tableau.length; i++) {
            if (tableau[i] > plusGrand) {
                plusGrand = tableau[i];
            }
        }
        return plusGrand;
    }

    public static void main(String[] args) {
        System.out.println(maximum(new int[]{3, 9, 2, 7})); // 9
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>
#include <algorithm>

int maximum(const std::vector<int>& v) {
    int plusGrand = v[0];
    for (size_t i = 1; i < v.size(); i++) {
        if (v[i] > plusGrand) {
            plusGrand = v[i];
        }
    }
    return plusGrand;
}

int main() {
    std::vector<int> v = {3, 9, 2, 7};
    std::cout << maximum(v) << std::endl;                        // 9
    std::cout << *std::max_element(v.begin(), v.end()) << "\n";  // variante
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 5
    {
        "id": "minimum",
        "titre": "Minimum d'une liste",
        "question": "Comment trouver le plus petit élément d'une liste ?",
        "mots_cles": "minimum, min, plus petit, valeur minimale, plus bas, liste, tableau, nombres",
        "explication": "On suppose que le premier élément est le plus petit, puis on parcourt le reste de la liste en remplaçant ce candidat dès qu'on trouve un élément plus petit.",
        "notes": {
            "python": "La fonction intégrée min() fait la même chose.",
            "c": "Le tableau doit contenir au moins un élément.",
            "java": "Le tableau doit contenir au moins un élément.",
            "c++": "std::min_element de <algorithm> renvoie un itérateur vers le plus petit élément.",
        },
        "code": {
            "python": r'''def minimum(liste):
    plus_petit = liste[0]
    for x in liste[1:]:
        if x < plus_petit:
            plus_petit = x
    return plus_petit

print(minimum([3, 9, 2, 7]))  # 2
# Variante : print(min([3, 9, 2, 7]))''',
            "c": r'''#include <stdio.h>

int minimum(int tableau[], int taille) {
    int plus_petit = tableau[0];
    for (int i = 1; i < taille; i++) {
        if (tableau[i] < plus_petit) {
            plus_petit = tableau[i];
        }
    }
    return plus_petit;
}

int main(void) {
    int t[] = {3, 9, 2, 7};
    printf("%d\n", minimum(t, 4));  /* 2 */
    return 0;
}''',
            "java": r'''public class Minimum {
    static int minimum(int[] tableau) {
        int plusPetit = tableau[0];
        for (int i = 1; i < tableau.length; i++) {
            if (tableau[i] < plusPetit) {
                plusPetit = tableau[i];
            }
        }
        return plusPetit;
    }

    public static void main(String[] args) {
        System.out.println(minimum(new int[]{3, 9, 2, 7})); // 2
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>
#include <algorithm>

int minimum(const std::vector<int>& v) {
    int plusPetit = v[0];
    for (size_t i = 1; i < v.size(); i++) {
        if (v[i] < plusPetit) {
            plusPetit = v[i];
        }
    }
    return plusPetit;
}

int main() {
    std::vector<int> v = {3, 9, 2, 7};
    std::cout << minimum(v) << std::endl;                        // 2
    std::cout << *std::min_element(v.begin(), v.end()) << "\n";  // variante
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 6
    {
        "id": "tri",
        "titre": "Trier une liste par ordre croissant",
        "question": "Comment trier une liste de nombres ?",
        "mots_cles": "tri, trier, ordonner, classer, ordre croissant, sort, tri à bulles, liste, tableau",
        "explication": "Le tri à bulles compare les éléments voisins et les échange s'ils sont dans le mauvais ordre, en répétant le parcours jusqu'à ce que la liste soit triée ; c'est simple à comprendre mais lent (O(n²)), les bibliothèques standard proposent des tris plus rapides.",
        "notes": {
            "python": "sorted(liste) renvoie une nouvelle liste triée, liste.sort() trie sur place.",
            "c": "La bibliothèque standard propose qsort() dans <stdlib.h>, qui demande une fonction de comparaison.",
            "java": "Arrays.sort(t) trie un tableau, Collections.sort(liste) trie une liste.",
            "c++": "std::sort de <algorithm> est la méthode habituelle.",
        },
        "code": {
            "python": r'''def tri_bulles(liste):
    t = list(liste)
    n = len(t)
    for i in range(n):
        for j in range(n - 1 - i):
            if t[j] > t[j + 1]:
                t[j], t[j + 1] = t[j + 1], t[j]
    return t

print(tri_bulles([5, 1, 4, 2]))  # [1, 2, 4, 5]
# Variante : sorted([5, 1, 4, 2]) ou liste.sort()''',
            "c": r'''#include <stdio.h>

void tri_bulles(int t[], int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (t[j] > t[j + 1]) {
                int tmp = t[j];
                t[j] = t[j + 1];
                t[j + 1] = tmp;
            }
        }
    }
}

int main(void) {
    int t[] = {5, 1, 4, 2};
    tri_bulles(t, 4);
    for (int i = 0; i < 4; i++) printf("%d ", t[i]);  /* 1 2 4 5 */
    printf("\n");
    return 0;
}''',
            "java": r'''import java.util.Arrays;

public class Tri {
    static void triBulles(int[] t) {
        for (int i = 0; i < t.length; i++) {
            for (int j = 0; j < t.length - 1 - i; j++) {
                if (t[j] > t[j + 1]) {
                    int tmp = t[j];
                    t[j] = t[j + 1];
                    t[j + 1] = tmp;
                }
            }
        }
    }

    public static void main(String[] args) {
        int[] t = {5, 1, 4, 2};
        triBulles(t);                            // ou Arrays.sort(t);
        System.out.println(Arrays.toString(t));  // [1, 2, 4, 5]
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>
#include <algorithm>

void triBulles(std::vector<int>& t) {
    for (size_t i = 0; i < t.size(); i++) {
        for (size_t j = 0; j + 1 < t.size() - i; j++) {
            if (t[j] > t[j + 1]) {
                std::swap(t[j], t[j + 1]);
            }
        }
    }
}

int main() {
    std::vector<int> v = {5, 1, 4, 2};
    triBulles(v);                           // ou std::sort(v.begin(), v.end());
    for (int x : v) std::cout << x << " ";  // 1 2 4 5
    std::cout << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 7
    {
        "id": "inversion_chaine",
        "titre": "Inverser une chaîne de caractères",
        "question": "Comment inverser une chaîne de caractères ?",
        "mots_cles": "inverser, inversion, renverser, retourner, à l'envers, miroir, reverse, chaîne, string, texte, caractères",
        "explication": "On lit les caractères de la fin vers le début (ou on échange le premier avec le dernier, le deuxième avec l'avant-dernier, etc.) pour construire la chaîne inversée.",
        "notes": {
            "python": "La tranche [::-1] parcourt la chaîne avec un pas de -1.",
            "c": "On échange les caractères en place, en partant des deux extrémités.",
            "java": "StringBuilder possède une méthode reverse() toute faite.",
            "c++": "std::reverse de <algorithm> inverse n'importe quelle séquence en place.",
        },
        "code": {
            "python": r'''def inverser(chaine):
    return chaine[::-1]

print(inverser("bonjour"))  # ruojnob
# Variante : "".join(reversed("bonjour"))''',
            "c": r'''#include <stdio.h>
#include <string.h>

void inverser(char *s) {
    int i = 0, j = strlen(s) - 1;
    while (i < j) {
        char tmp = s[i];
        s[i] = s[j];
        s[j] = tmp;
        i++;
        j--;
    }
}

int main(void) {
    char s[] = "bonjour";
    inverser(s);
    printf("%s\n", s);  /* ruojnob */
    return 0;
}''',
            "java": r'''public class Inverser {
    static String inverser(String s) {
        return new StringBuilder(s).reverse().toString();
    }

    public static void main(String[] args) {
        System.out.println(inverser("bonjour")); // ruojnob
    }
}''',
            "c++": r'''#include <iostream>
#include <string>
#include <algorithm>

std::string inverser(std::string s) {
    std::reverse(s.begin(), s.end());
    return s;
}

int main() {
    std::cout << inverser("bonjour") << std::endl;  // ruojnob
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 8
    {
        "id": "palindrome",
        "titre": "Tester si une chaîne est un palindrome",
        "question": "Comment vérifier qu'un mot est un palindrome ?",
        "mots_cles": "palindrome, symétrique, se lit dans les deux sens, kayak, chaîne, string, mot, tester, vérifier",
        "explication": "Un palindrome se lit de la même façon dans les deux sens : on compare le premier caractère avec le dernier, le deuxième avec l'avant-dernier, et ainsi de suite jusqu'au milieu.",
        "notes": {
            "python": "On peut aussi comparer la chaîne avec son inverse chaine[::-1].",
            "c": "La fonction renvoie 1 pour vrai et 0 pour faux, le C n'ayant pas de type booléen sans <stdbool.h>.",
            "java": "charAt(i) permet d'accéder au i-ème caractère.",
            "c++": "std::equal compare la première moitié avec la chaîne lue à l'envers (rbegin).",
        },
        "code": {
            "python": r'''def est_palindrome(chaine):
    s = chaine.lower().replace(" ", "")
    return s == s[::-1]

print(est_palindrome("kayak"))   # True
print(est_palindrome("python"))  # False''',
            "c": r'''#include <stdio.h>
#include <string.h>

int est_palindrome(const char *s) {
    int i = 0, j = strlen(s) - 1;
    while (i < j) {
        if (s[i] != s[j]) return 0;
        i++;
        j--;
    }
    return 1;
}

int main(void) {
    printf("%d\n", est_palindrome("kayak"));   /* 1 */
    printf("%d\n", est_palindrome("python"));  /* 0 */
    return 0;
}''',
            "java": r'''public class Palindrome {
    static boolean estPalindrome(String s) {
        int i = 0, j = s.length() - 1;
        while (i < j) {
            if (s.charAt(i) != s.charAt(j)) return false;
            i++;
            j--;
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(estPalindrome("kayak"));  // true
        System.out.println(estPalindrome("python")); // false
    }
}''',
            "c++": r'''#include <iostream>
#include <string>
#include <algorithm>

bool estPalindrome(const std::string& s) {
    return std::equal(s.begin(), s.begin() + s.size() / 2, s.rbegin());
}

int main() {
    std::cout << estPalindrome("kayak") << std::endl;   // 1
    std::cout << estPalindrome("python") << std::endl;  // 0
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 9
    {
        "id": "factorielle",
        "titre": "Calculer une factorielle",
        "question": "Comment calculer la factorielle d'un nombre ?",
        "mots_cles": "factorielle, factorial, n!, récursif, récursion, récursivité, produit des entiers, nombre",
        "explication": "La factorielle de n est le produit 1 × 2 × ... × n ; on l'écrit naturellement de façon récursive : n! = n × (n-1)! avec 0! = 1! = 1.",
        "notes": {
            "python": "math.factorial(n) existe dans la bibliothèque standard.",
            "c": "On renvoie un long car la factorielle grandit très vite (13! dépasse un int 32 bits).",
            "java": "On renvoie un long car la factorielle grandit très vite (13! dépasse un int).",
            "c++": "On renvoie un long car la factorielle grandit très vite ; une version itérative avec une boucle for est aussi possible.",
        },
        "code": {
            "python": r'''def factorielle(n):
    if n <= 1:
        return 1
    return n * factorielle(n - 1)

print(factorielle(5))  # 120
# Variante : import math ; math.factorial(5)''',
            "c": r'''#include <stdio.h>

long factorielle(int n) {
    if (n <= 1) return 1;
    return n * factorielle(n - 1);
}

int main(void) {
    printf("%ld\n", factorielle(5));  /* 120 */
    return 0;
}''',
            "java": r'''public class Factorielle {
    static long factorielle(int n) {
        if (n <= 1) return 1;
        return n * factorielle(n - 1);
    }

    public static void main(String[] args) {
        System.out.println(factorielle(5)); // 120
    }
}''',
            "c++": r'''#include <iostream>

long factorielle(int n) {
    if (n <= 1) return 1;
    return n * factorielle(n - 1);
}

int main() {
    std::cout << factorielle(5) << std::endl;  // 120
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 10
    {
        "id": "fibonacci",
        "titre": "Suite de Fibonacci",
        "question": "Comment calculer le n-ième terme de la suite de Fibonacci ?",
        "mots_cles": "fibonacci, suite, séquence, terme, itératif, boucle, nombre, 0 1 1 2 3 5 8",
        "explication": "Chaque terme est la somme des deux précédents (0, 1, 1, 2, 3, 5, 8...) ; la version itérative garde seulement les deux derniers termes en mémoire et avance n fois.",
        "notes": {
            "python": "L'affectation multiple a, b = b, a + b évite une variable temporaire.",
            "c": "Une variable temporaire « suivant » est nécessaire pour faire avancer les deux termes.",
            "java": "Une variable temporaire « suivant » est nécessaire pour faire avancer les deux termes.",
            "c++": "Une variable temporaire « suivant » est nécessaire pour faire avancer les deux termes.",
        },
        "code": {
            "python": r'''def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print([fibonacci(i) for i in range(10)])  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]''',
            "c": r'''#include <stdio.h>

long fibonacci(int n) {
    long a = 0, b = 1;
    for (int i = 0; i < n; i++) {
        long suivant = a + b;
        a = b;
        b = suivant;
    }
    return a;
}

int main(void) {
    for (int i = 0; i < 10; i++) printf("%ld ", fibonacci(i));  /* 0 1 1 2 3 5 8 13 21 34 */
    printf("\n");
    return 0;
}''',
            "java": r'''public class Fibonacci {
    static long fibonacci(int n) {
        long a = 0, b = 1;
        for (int i = 0; i < n; i++) {
            long suivant = a + b;
            a = b;
            b = suivant;
        }
        return a;
    }

    public static void main(String[] args) {
        for (int i = 0; i < 10; i++) System.out.print(fibonacci(i) + " "); // 0 1 1 2 3 5 8 13 21 34
        System.out.println();
    }
}''',
            "c++": r'''#include <iostream>

long fibonacci(int n) {
    long a = 0, b = 1;
    for (int i = 0; i < n; i++) {
        long suivant = a + b;
        a = b;
        b = suivant;
    }
    return a;
}

int main() {
    for (int i = 0; i < 10; i++) std::cout << fibonacci(i) << " ";  // 0 1 1 2 3 5 8 13 21 34
    std::cout << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 11
    {
        "id": "nombre_premier",
        "titre": "Tester si un nombre est premier",
        "question": "Comment savoir si un nombre est premier ?",
        "mots_cles": "premier, primalité, nombre premier, diviseur, divisible, modulo, prime, tester, vérifier",
        "explication": "Un nombre est premier s'il n'a aucun diviseur entre 2 et sa racine carrée ; on teste donc les diviseurs i tant que i × i ≤ n, ce qui évite de parcourir tous les entiers jusqu'à n.",
        "notes": {
            "python": "L'opérateur % donne le reste de la division entière.",
            "c": "La fonction renvoie 1 pour vrai et 0 pour faux.",
            "java": "La fonction renvoie un boolean.",
            "c++": "La fonction renvoie un bool.",
        },
        "code": {
            "python": r'''def est_premier(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

print([n for n in range(20) if est_premier(n)])  # [2, 3, 5, 7, 11, 13, 17, 19]''',
            "c": r'''#include <stdio.h>

int est_premier(int n) {
    if (n < 2) return 0;
    for (int i = 2; i * i <= n; i++) {
        if (n % i == 0) return 0;
    }
    return 1;
}

int main(void) {
    for (int n = 0; n < 20; n++) {
        if (est_premier(n)) printf("%d ", n);  /* 2 3 5 7 11 13 17 19 */
    }
    printf("\n");
    return 0;
}''',
            "java": r'''public class Premier {
    static boolean estPremier(int n) {
        if (n < 2) return false;
        for (int i = 2; i * i <= n; i++) {
            if (n % i == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        for (int n = 0; n < 20; n++) {
            if (estPremier(n)) System.out.print(n + " "); // 2 3 5 7 11 13 17 19
        }
        System.out.println();
    }
}''',
            "c++": r'''#include <iostream>

bool estPremier(int n) {
    if (n < 2) return false;
    for (int i = 2; i * i <= n; i++) {
        if (n % i == 0) return false;
    }
    return true;
}

int main() {
    for (int n = 0; n < 20; n++) {
        if (estPremier(n)) std::cout << n << " ";  // 2 3 5 7 11 13 17 19
    }
    std::cout << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 12
    {
        "id": "pgcd",
        "titre": "PGCD de deux nombres (algorithme d'Euclide)",
        "question": "Comment calculer le PGCD de deux entiers ?",
        "mots_cles": "pgcd, plus grand commun diviseur, euclide, gcd, diviseur, reste, modulo, deux nombres, entiers",
        "explication": "L'algorithme d'Euclide remplace (a, b) par (b, a mod b) tant que b n'est pas nul ; quand b vaut zéro, a est le plus grand commun diviseur.",
        "notes": {
            "python": "math.gcd(a, b) existe dans la bibliothèque standard.",
            "c": "Une variable « reste » sert à faire tourner les deux valeurs.",
            "java": "Une variable « reste » sert à faire tourner les deux valeurs.",
            "c++": "Depuis C++17, std::gcd est disponible dans <numeric>.",
        },
        "code": {
            "python": r'''def pgcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(pgcd(48, 18))  # 6
# Variante : import math ; math.gcd(48, 18)''',
            "c": r'''#include <stdio.h>

int pgcd(int a, int b) {
    while (b != 0) {
        int reste = a % b;
        a = b;
        b = reste;
    }
    return a;
}

int main(void) {
    printf("%d\n", pgcd(48, 18));  /* 6 */
    return 0;
}''',
            "java": r'''public class Pgcd {
    static int pgcd(int a, int b) {
        while (b != 0) {
            int reste = a % b;
            a = b;
            b = reste;
        }
        return a;
    }

    public static void main(String[] args) {
        System.out.println(pgcd(48, 18)); // 6
    }
}''',
            "c++": r'''#include <iostream>
#include <numeric>

int pgcd(int a, int b) {
    while (b != 0) {
        int reste = a % b;
        a = b;
        b = reste;
    }
    return a;
}

int main() {
    std::cout << pgcd(48, 18) << std::endl;      // 6
    std::cout << std::gcd(48, 18) << std::endl;  // variante C++17
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 13
    {
        "id": "puissance",
        "titre": "Élever un nombre à une puissance",
        "question": "Comment calculer une puissance (base exposant) ?",
        "mots_cles": "puissance, exposant, élever, carré, cube, pow, power, multiplication répétée, nombre",
        "explication": "Élever une base à un exposant entier revient à multiplier la base par elle-même exposant fois ; une boucle suffit, et les bibliothèques standard proposent une fonction pow pour les cas généraux (exposants réels).",
        "notes": {
            "python": "L'opérateur ** et la fonction pow() sont intégrés au langage.",
            "c": "pow() de <math.h> renvoie un double ; il faut compiler avec -lm sous Linux.",
            "java": "Math.pow(base, exposant) renvoie un double.",
            "c++": "std::pow de <cmath> renvoie un double.",
        },
        "code": {
            "python": r'''def puissance(base, exposant):
    resultat = 1
    for _ in range(exposant):
        resultat *= base
    return resultat

print(puissance(2, 10))  # 1024
# Variante : 2 ** 10 ou pow(2, 10)''',
            "c": r'''#include <stdio.h>
#include <math.h>

long puissance(int base, int exposant) {
    long resultat = 1;
    for (int i = 0; i < exposant; i++) {
        resultat *= base;
    }
    return resultat;
}

int main(void) {
    printf("%ld\n", puissance(2, 10));  /* 1024 */
    printf("%.0f\n", pow(2, 10));       /* variante avec math.h (compiler avec -lm) */
    return 0;
}''',
            "java": r'''public class Puissance {
    static long puissance(int base, int exposant) {
        long resultat = 1;
        for (int i = 0; i < exposant; i++) {
            resultat *= base;
        }
        return resultat;
    }

    public static void main(String[] args) {
        System.out.println(puissance(2, 10));  // 1024
        System.out.println(Math.pow(2, 10));   // 1024.0 (variante)
    }
}''',
            "c++": r'''#include <iostream>
#include <cmath>

long puissance(int base, int exposant) {
    long resultat = 1;
    for (int i = 0; i < exposant; i++) {
        resultat *= base;
    }
    return resultat;
}

int main() {
    std::cout << puissance(2, 10) << std::endl;  // 1024
    std::cout << std::pow(2, 10) << std::endl;   // 1024 (variante)
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 14
    {
        "id": "lecture_fichier",
        "titre": "Lire un fichier texte ligne par ligne",
        "question": "Comment lire le contenu d'un fichier texte ?",
        "mots_cles": "lire, lecture, ouvrir, fichier, texte, ligne par ligne, read, open, entrée, parcourir un fichier",
        "explication": "On ouvre le fichier en lecture, on lit chaque ligne dans une boucle jusqu'à la fin du fichier, puis on referme le fichier ; il faut aussi gérer le cas où le fichier n'existe pas.",
        "notes": {
            "python": "Le bloc with referme automatiquement le fichier, même en cas d'erreur.",
            "c": "fgets lit une ligne à la fois dans un tampon de taille fixe ; fopen renvoie NULL en cas d'échec.",
            "java": "Le try-with-resources referme automatiquement le BufferedReader.",
            "c++": "std::getline lit une ligne à la fois ; le ifstream se referme tout seul à la fin de sa portée.",
        },
        "code": {
            "python": r'''with open("donnees.txt", "r", encoding="utf-8") as fichier:
    for numero, ligne in enumerate(fichier, start=1):
        print(numero, ligne.rstrip("\n"))

# Variante : tout lire d'un coup
# contenu = open("donnees.txt", encoding="utf-8").read()''',
            "c": r'''#include <stdio.h>

int main(void) {
    FILE *f = fopen("donnees.txt", "r");
    if (f == NULL) {
        perror("Impossible d'ouvrir le fichier");
        return 1;
    }
    char ligne[256];
    int numero = 1;
    while (fgets(ligne, sizeof ligne, f) != NULL) {
        printf("%d %s", numero++, ligne);
    }
    fclose(f);
    return 0;
}''',
            "java": r'''import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class LireFichier {
    public static void main(String[] args) throws IOException {
        try (BufferedReader lecteur = new BufferedReader(new FileReader("donnees.txt"))) {
            String ligne;
            int numero = 1;
            while ((ligne = lecteur.readLine()) != null) {
                System.out.println(numero++ + " " + ligne);
            }
        }
    }
}''',
            "c++": r'''#include <iostream>
#include <fstream>
#include <string>

int main() {
    std::ifstream fichier("donnees.txt");
    if (!fichier) {
        std::cerr << "Impossible d'ouvrir le fichier" << std::endl;
        return 1;
    }
    std::string ligne;
    int numero = 1;
    while (std::getline(fichier, ligne)) {
        std::cout << numero++ << " " << ligne << std::endl;
    }
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 15
    {
        "id": "ecriture_fichier",
        "titre": "Écrire dans un fichier texte",
        "question": "Comment écrire du texte dans un fichier ?",
        "mots_cles": "écrire, écriture, enregistrer, sauvegarder, créer un fichier, write, fichier, texte, sortie, ajouter à la fin",
        "explication": "On ouvre le fichier en écriture (ce qui le crée ou l'écrase), on y écrit les lignes une à une, puis on le referme ; un mode « ajout » permet d'écrire à la suite du contenu existant sans l'écraser.",
        "notes": {
            "python": "Le mode \"w\" écrase, le mode \"a\" ajoute à la fin.",
            "c": "Le mode \"w\" écrase, le mode \"a\" ajoute à la fin ; fprintf s'utilise comme printf.",
            "java": "PrintWriter offre println ; new FileWriter(nom, true) ouvre en mode ajout.",
            "c++": "std::ofstream s'utilise comme std::cout ; le drapeau std::ios::app ouvre en mode ajout.",
        },
        "code": {
            "python": r'''lignes = ["première ligne", "deuxième ligne"]
with open("sortie.txt", "w", encoding="utf-8") as fichier:
    for ligne in lignes:
        fichier.write(ligne + "\n")

# Mode "a" (append) pour ajouter à la fin sans écraser :
# with open("sortie.txt", "a", encoding="utf-8") as fichier: ...''',
            "c": r'''#include <stdio.h>

int main(void) {
    FILE *f = fopen("sortie.txt", "w");  /* "a" pour ajouter à la fin */
    if (f == NULL) {
        perror("Impossible de créer le fichier");
        return 1;
    }
    fprintf(f, "première ligne\n");
    fprintf(f, "deuxième ligne\n");
    fclose(f);
    return 0;
}''',
            "java": r'''import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;

public class EcrireFichier {
    public static void main(String[] args) throws IOException {
        try (PrintWriter sortie = new PrintWriter(new FileWriter("sortie.txt"))) {
            sortie.println("première ligne");
            sortie.println("deuxième ligne");
        }
        // new FileWriter("sortie.txt", true) pour ajouter à la fin
    }
}''',
            "c++": r'''#include <fstream>

int main() {
    std::ofstream fichier("sortie.txt");  // std::ofstream f("sortie.txt", std::ios::app) pour ajouter
    fichier << "première ligne" << std::endl;
    fichier << "deuxième ligne" << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 16
    {
        "id": "compter_mots",
        "titre": "Compter les occurrences des mots d'un texte",
        "question": "Comment compter le nombre de fois que chaque mot apparaît dans un texte ?",
        "mots_cles": "compter, occurrences, fréquence, dictionnaire, table de hachage, map, mots, texte, comptage, histogramme",
        "explication": "On découpe le texte en mots puis on utilise un dictionnaire (table associative) mot → compteur : pour chaque mot rencontré on incrémente son compteur, en le créant à zéro s'il n'existe pas encore.",
        "notes": {
            "python": "dict.get(mot, 0) renvoie 0 si le mot est absent ; collections.Counter fait tout ça en une ligne.",
            "c": "Le C standard n'a pas de table de hachage : l'exemple compte les occurrences d'un seul mot donné avec strtok et strcmp.",
            "java": "HashMap.getOrDefault(mot, 0) renvoie 0 si le mot est absent.",
            "c++": "std::map crée automatiquement l'entrée à 0 lors du premier compteur[mot]++.",
        },
        "code": {
            "python": r'''def compter_mots(texte):
    compteur = {}
    for mot in texte.lower().split():
        compteur[mot] = compteur.get(mot, 0) + 1
    return compteur

print(compter_mots("le chat et le chien"))  # {'le': 2, 'chat': 1, 'et': 1, 'chien': 1}
# Variante : from collections import Counter ; Counter(texte.split())''',
            "c": r'''#include <stdio.h>
#include <string.h>

/* Compte les occurrences d'un mot donné (pas de table de hachage en C standard). */
int compter_mot(const char *texte, const char *cible) {
    char copie[256];
    strncpy(copie, texte, sizeof copie - 1);
    copie[sizeof copie - 1] = '\0';
    int compte = 0;
    char *mot = strtok(copie, " ");
    while (mot != NULL) {
        if (strcmp(mot, cible) == 0) compte++;
        mot = strtok(NULL, " ");
    }
    return compte;
}

int main(void) {
    printf("%d\n", compter_mot("le chat et le chien", "le"));  /* 2 */
    return 0;
}''',
            "java": r'''import java.util.HashMap;
import java.util.Map;

public class CompterMots {
    static Map<String, Integer> compterMots(String texte) {
        Map<String, Integer> compteur = new HashMap<>();
        for (String mot : texte.toLowerCase().split("\\s+")) {
            compteur.put(mot, compteur.getOrDefault(mot, 0) + 1);
        }
        return compteur;
    }

    public static void main(String[] args) {
        System.out.println(compterMots("le chat et le chien")); // {le=2, chat=1, et=1, chien=1}
    }
}''',
            "c++": r'''#include <iostream>
#include <map>
#include <sstream>
#include <string>

std::map<std::string, int> compterMots(const std::string& texte) {
    std::map<std::string, int> compteur;
    std::istringstream flux(texte);
    std::string mot;
    while (flux >> mot) {
        compteur[mot]++;
    }
    return compteur;
}

int main() {
    for (const auto& [mot, n] : compterMots("le chat et le chien")) {
        std::cout << mot << " : " << n << std::endl;  // chat : 1, chien : 1, et : 1, le : 2
    }
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 17
    {
        "id": "recherche_element",
        "titre": "Rechercher un élément dans une liste (recherche linéaire)",
        "question": "Comment trouver la position d'un élément dans une liste ?",
        "mots_cles": "rechercher, recherche linéaire, séquentielle, trouver, position, indice, index, contient, appartient, présent, liste, tableau",
        "explication": "La recherche linéaire parcourt la liste du début à la fin et renvoie l'indice du premier élément égal à la valeur cherchée, ou -1 si la valeur est absente.",
        "notes": {
            "python": "liste.index(valeur) fait pareil mais lève une exception si absent ; « valeur in liste » teste juste la présence.",
            "c": "Renvoyer -1 est la convention habituelle pour « non trouvé ».",
            "java": "Pour une List, indexOf(valeur) et contains(valeur) existent déjà.",
            "c++": "std::find de <algorithm> renvoie un itérateur ; on le compare à end() pour savoir si la valeur est absente.",
        },
        "code": {
            "python": r'''def rechercher(liste, valeur):
    for indice, element in enumerate(liste):
        if element == valeur:
            return indice
    return -1

print(rechercher([4, 8, 15, 16], 15))  # 2
print(rechercher([4, 8, 15, 16], 42))  # -1
# Variante : liste.index(15), ou "15 in liste" pour tester la présence''',
            "c": r'''#include <stdio.h>

int rechercher(int tableau[], int taille, int valeur) {
    for (int i = 0; i < taille; i++) {
        if (tableau[i] == valeur) return i;
    }
    return -1;
}

int main(void) {
    int t[] = {4, 8, 15, 16};
    printf("%d\n", rechercher(t, 4, 15));  /* 2 */
    printf("%d\n", rechercher(t, 4, 42));  /* -1 */
    return 0;
}''',
            "java": r'''public class Rechercher {
    static int rechercher(int[] tableau, int valeur) {
        for (int i = 0; i < tableau.length; i++) {
            if (tableau[i] == valeur) return i;
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] t = {4, 8, 15, 16};
        System.out.println(rechercher(t, 15)); // 2
        System.out.println(rechercher(t, 42)); // -1
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>
#include <algorithm>

int rechercher(const std::vector<int>& v, int valeur) {
    for (size_t i = 0; i < v.size(); i++) {
        if (v[i] == valeur) return i;
    }
    return -1;
}

int main() {
    std::vector<int> v = {4, 8, 15, 16};
    std::cout << rechercher(v, 15) << std::endl;  // 2
    std::cout << rechercher(v, 42) << std::endl;  // -1
    auto it = std::find(v.begin(), v.end(), 15);  // variante : it != v.end() si trouvé
    std::cout << (it - v.begin()) << std::endl;   // 2
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 18
    {
        "id": "recherche_dichotomique",
        "titre": "Recherche dichotomique dans une liste triée",
        "question": "Comment faire une recherche dichotomique (binaire) dans un tableau trié ?",
        "mots_cles": "dichotomie, dichotomique, binaire, binary search, recherche rapide, liste triée, tableau trié, milieu, logarithmique",
        "explication": "Dans une liste triée, on compare la valeur cherchée à l'élément du milieu : si elle est plus petite on continue dans la moitié gauche, sinon dans la moitié droite, en divisant l'intervalle par deux à chaque étape (complexité O(log n)).",
        "notes": {
            "python": "Le module bisect (bisect.bisect_left) implémente cette recherche.",
            "c": "bsearch() de <stdlib.h> est la version de la bibliothèque standard.",
            "java": "Arrays.binarySearch(t, valeur) est la version de la bibliothèque standard.",
            "c++": "std::binary_search et std::lower_bound de <algorithm> sont les versions de la bibliothèque standard.",
        },
        "code": {
            "python": r'''def recherche_dichotomique(liste_triee, valeur):
    gauche, droite = 0, len(liste_triee) - 1
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        if liste_triee[milieu] == valeur:
            return milieu
        if liste_triee[milieu] < valeur:
            gauche = milieu + 1
        else:
            droite = milieu - 1
    return -1

print(recherche_dichotomique([1, 3, 5, 7, 9, 11], 7))  # 3
# Variante : import bisect ; bisect.bisect_left(liste, 7)''',
            "c": r'''#include <stdio.h>

int recherche_dichotomique(int t[], int n, int valeur) {
    int gauche = 0, droite = n - 1;
    while (gauche <= droite) {
        int milieu = (gauche + droite) / 2;
        if (t[milieu] == valeur) return milieu;
        if (t[milieu] < valeur) gauche = milieu + 1;
        else droite = milieu - 1;
    }
    return -1;
}

int main(void) {
    int t[] = {1, 3, 5, 7, 9, 11};
    printf("%d\n", recherche_dichotomique(t, 6, 7));  /* 3 */
    return 0;
}''',
            "java": r'''public class Dichotomie {
    static int rechercheDichotomique(int[] t, int valeur) {
        int gauche = 0, droite = t.length - 1;
        while (gauche <= droite) {
            int milieu = (gauche + droite) / 2;
            if (t[milieu] == valeur) return milieu;
            if (t[milieu] < valeur) gauche = milieu + 1;
            else droite = milieu - 1;
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] t = {1, 3, 5, 7, 9, 11};
        System.out.println(rechercheDichotomique(t, 7)); // 3
        // Variante : java.util.Arrays.binarySearch(t, 7)
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>
#include <algorithm>

int rechercheDichotomique(const std::vector<int>& t, int valeur) {
    int gauche = 0, droite = t.size() - 1;
    while (gauche <= droite) {
        int milieu = (gauche + droite) / 2;
        if (t[milieu] == valeur) return milieu;
        if (t[milieu] < valeur) gauche = milieu + 1;
        else droite = milieu - 1;
    }
    return -1;
}

int main() {
    std::vector<int> t = {1, 3, 5, 7, 9, 11};
    std::cout << rechercheDichotomique(t, 7) << std::endl;           // 3
    std::cout << std::binary_search(t.begin(), t.end(), 7) << "\n";  // 1 (variante)
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 19
    {
        "id": "doublons",
        "titre": "Supprimer les doublons d'une liste",
        "question": "Comment enlever les éléments en double d'une liste ?",
        "mots_cles": "doublons, doublon, dupliqués, répétitions, unique, distinct, supprimer, enlever, dédoublonner, liste, tableau, ensemble, set",
        "explication": "On parcourt la liste en gardant en mémoire les éléments déjà vus (dans un ensemble) et on ne conserve que ceux rencontrés pour la première fois, ce qui préserve l'ordre d'apparition.",
        "notes": {
            "python": "list(dict.fromkeys(liste)) garde l'ordre ; list(set(liste)) est plus court mais perd l'ordre.",
            "c": "Sans ensemble en C standard, on vérifie la présence dans le tableau de sortie avec une boucle imbriquée.",
            "java": "LinkedHashSet supprime les doublons en conservant l'ordre d'insertion.",
            "c++": "std::set::insert renvoie une paire dont le second membre indique si l'élément était nouveau.",
        },
        "code": {
            "python": r'''def sans_doublons(liste):
    resultat = []
    vus = set()
    for x in liste:
        if x not in vus:
            vus.add(x)
            resultat.append(x)
    return resultat

print(sans_doublons([1, 2, 2, 3, 1]))  # [1, 2, 3]
# Variante : list(dict.fromkeys(liste)) garde l'ordre ; list(set(liste)) ne le garde pas''',
            "c": r'''#include <stdio.h>

/* Copie les éléments dans "sortie" en ignorant ceux déjà présents. Renvoie la nouvelle taille. */
int sans_doublons(int entree[], int taille, int sortie[]) {
    int n = 0;
    for (int i = 0; i < taille; i++) {
        int deja_vu = 0;
        for (int j = 0; j < n; j++) {
            if (sortie[j] == entree[i]) { deja_vu = 1; break; }
        }
        if (!deja_vu) sortie[n++] = entree[i];
    }
    return n;
}

int main(void) {
    int t[] = {1, 2, 2, 3, 1};
    int s[5];
    int n = sans_doublons(t, 5, s);
    for (int i = 0; i < n; i++) printf("%d ", s[i]);  /* 1 2 3 */
    printf("\n");
    return 0;
}''',
            "java": r'''import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;

public class Doublons {
    static List<Integer> sansDoublons(List<Integer> liste) {
        return new ArrayList<>(new LinkedHashSet<>(liste)); // LinkedHashSet garde l'ordre
    }

    public static void main(String[] args) {
        System.out.println(sansDoublons(List.of(1, 2, 2, 3, 1))); // [1, 2, 3]
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>
#include <set>

std::vector<int> sansDoublons(const std::vector<int>& v) {
    std::vector<int> resultat;
    std::set<int> vus;
    for (int x : v) {
        if (vus.insert(x).second) {  // second vaut true si x n'était pas déjà présent
            resultat.push_back(x);
        }
    }
    return resultat;
}

int main() {
    for (int x : sansDoublons({1, 2, 2, 3, 1})) std::cout << x << " ";  // 1 2 3
    std::cout << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 20
    {
        "id": "chaine_vers_entier",
        "titre": "Convertir une chaîne de caractères en entier",
        "question": "Comment convertir une chaîne de caractères en nombre entier ?",
        "mots_cles": "convertir, conversion, chaîne, string, entier, int, nombre, parser, parse, transformer, texte en nombre, cast",
        "explication": "Chaque langage fournit une fonction de conversion texte → entier ; il faut prévoir le cas où le texte n'est pas un nombre valide, qui déclenche une erreur ou renvoie une valeur particulière.",
        "notes": {
            "python": "int() lève ValueError si le texte n'est pas un entier ; float() convertit en nombre décimal.",
            "c": "atoi ne signale pas les erreurs ; strtol permet de vérifier où la lecture s'est arrêtée.",
            "java": "Integer.parseInt lève NumberFormatException si le texte n'est pas un entier ; Double.parseDouble pour un décimal.",
            "c++": "std::stoi lève std::invalid_argument si le texte n'est pas un entier ; std::stod pour un décimal.",
        },
        "code": {
            "python": r'''texte = "42"
nombre = int(texte)
print(nombre + 1)  # 43

# Gérer une chaîne invalide
try:
    int("abc")
except ValueError:
    print("Ce n'est pas un entier")
# float("3.14") pour un nombre décimal''',
            "c": r'''#include <stdio.h>
#include <stdlib.h>

int main(void) {
    const char *texte = "42";
    int nombre = atoi(texte);          /* simple mais sans détection d'erreur */
    printf("%d\n", nombre + 1);        /* 43 */

    char *fin;
    long valeur = strtol("abc", &fin, 10);
    if (*fin != '\0') {
        printf("Ce n'est pas un entier\n");
    }
    (void) valeur;
    return 0;
}''',
            "java": r'''public class Conversion {
    public static void main(String[] args) {
        String texte = "42";
        int nombre = Integer.parseInt(texte);
        System.out.println(nombre + 1); // 43

        try {
            Integer.parseInt("abc");
        } catch (NumberFormatException e) {
            System.out.println("Ce n'est pas un entier");
        }
        // Double.parseDouble("3.14") pour un nombre décimal
    }
}''',
            "c++": r'''#include <iostream>
#include <string>
#include <stdexcept>

int main() {
    std::string texte = "42";
    int nombre = std::stoi(texte);
    std::cout << nombre + 1 << std::endl;  // 43

    try {
        std::stoi("abc");
    } catch (const std::invalid_argument&) {
        std::cout << "Ce n'est pas un entier" << std::endl;
    }
    // std::stod("3.14") pour un nombre décimal
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 21
    {
        "id": "majuscules",
        "titre": "Mettre une chaîne en majuscules",
        "question": "Comment convertir un texte en majuscules ?",
        "mots_cles": "majuscules, minuscules, capitale, upper, lower, casse, convertir, chaîne, string, texte, lettres",
        "explication": "On transforme chaque lettre de la chaîne en sa version majuscule ; les langages de haut niveau ont une méthode toute faite, en C on applique toupper caractère par caractère.",
        "notes": {
            "python": "upper(), lower(), capitalize() et title() couvrent les cas courants.",
            "c": "toupper de <ctype.h> ne gère que l'ASCII : les lettres accentuées ne sont pas converties.",
            "java": "toUpperCase() et toLowerCase() renvoient une nouvelle chaîne (les String sont immuables).",
            "c++": "std::transform applique std::toupper à chaque caractère en place.",
        },
        "code": {
            "python": r'''texte = "bonjour le monde"
print(texte.upper())       # BONJOUR LE MONDE
print(texte.capitalize())  # Bonjour le monde
print(texte.title())       # Bonjour Le Monde
# .lower() pour l'inverse''',
            "c": r'''#include <stdio.h>
#include <ctype.h>

void majuscules(char *s) {
    for (int i = 0; s[i] != '\0'; i++) {
        s[i] = toupper((unsigned char) s[i]);
    }
}

int main(void) {
    char texte[] = "bonjour le monde";
    majuscules(texte);
    printf("%s\n", texte);  /* BONJOUR LE MONDE */
    return 0;
}''',
            "java": r'''public class Majuscules {
    public static void main(String[] args) {
        String texte = "bonjour le monde";
        System.out.println(texte.toUpperCase()); // BONJOUR LE MONDE
        System.out.println(texte.toLowerCase()); // bonjour le monde
    }
}''',
            "c++": r'''#include <iostream>
#include <string>
#include <algorithm>
#include <cctype>

int main() {
    std::string texte = "bonjour le monde";
    std::transform(texte.begin(), texte.end(), texte.begin(),
                   [](unsigned char c) { return std::toupper(c); });
    std::cout << texte << std::endl;  // BONJOUR LE MONDE
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 22
    {
        "id": "decouper_phrase",
        "titre": "Découper une phrase en mots",
        "question": "Comment découper une phrase en une liste de mots ?",
        "mots_cles": "découper, séparer, split, mots, phrase, tokeniser, espaces, séparateur, chaîne, string, liste de mots",
        "explication": "On coupe la chaîne à chaque espace (ou autre séparateur) pour obtenir une liste de mots ; c'est la première étape de tout traitement de texte, y compris la tokenisation vue en cours.",
        "notes": {
            "python": "split() sans argument coupe sur les espaces multiples ; split(\",\") coupe sur un autre séparateur.",
            "c": "strtok modifie la chaîne d'origine en y insérant des '\\0' ; il faut donc travailler sur une copie modifiable.",
            "java": "split prend une expression régulière : \"\\\\s+\" signifie un ou plusieurs espaces.",
            "c++": "L'opérateur >> sur un istringstream lit un mot à la fois en sautant les espaces.",
        },
        "code": {
            "python": r'''phrase = "le chat dort sur le canapé"
mots = phrase.split()          # découpe sur les espaces
print(mots)                    # ['le', 'chat', 'dort', 'sur', 'le', 'canapé']
print(len(mots))               # 6
print("a,b,c".split(","))      # ['a', 'b', 'c'] avec un autre séparateur''',
            "c": r'''#include <stdio.h>
#include <string.h>

int main(void) {
    char phrase[] = "le chat dort sur le canapé";  /* strtok modifie la chaîne */
    int nb = 0;
    char *mot = strtok(phrase, " ");
    while (mot != NULL) {
        printf("[%s] ", mot);
        nb++;
        mot = strtok(NULL, " ");
    }
    printf("\n%d mots\n", nb);  /* 6 mots */
    return 0;
}''',
            "java": r'''import java.util.Arrays;

public class Decouper {
    public static void main(String[] args) {
        String phrase = "le chat dort sur le canapé";
        String[] mots = phrase.split("\\s+");      // "\\s+" = un ou plusieurs espaces
        System.out.println(Arrays.toString(mots)); // [le, chat, dort, sur, le, canapé]
        System.out.println(mots.length);           // 6
    }
}''',
            "c++": r'''#include <iostream>
#include <sstream>
#include <string>
#include <vector>

int main() {
    std::string phrase = "le chat dort sur le canapé";
    std::istringstream flux(phrase);
    std::vector<std::string> mots;
    std::string mot;
    while (flux >> mot) {
        mots.push_back(mot);
    }
    for (const auto& m : mots) std::cout << "[" << m << "] ";  // [le] [chat] [dort] ...
    std::cout << "\n" << mots.size() << " mots" << std::endl;   // 6 mots
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 23
    {
        "id": "nombres_pairs",
        "titre": "Filtrer les nombres pairs d'une liste",
        "question": "Comment garder seulement les nombres pairs d'une liste ?",
        "mots_cles": "pairs, pair, impairs, filtrer, filtre, sélectionner, modulo, divisible par deux, liste, tableau, nombres, filter",
        "explication": "Un nombre est pair si le reste de sa division par 2 vaut zéro (n % 2 == 0) ; on parcourt la liste et on ne garde que les éléments qui vérifient cette condition.",
        "notes": {
            "python": "La compréhension de liste [n for n in nombres if condition] est l'écriture idiomatique ; filter() est une variante.",
            "c": "sizeof nombres / sizeof nombres[0] donne le nombre d'éléments d'un tableau déclaré localement.",
            "java": "Les streams (filter + collect) évitent la boucle explicite.",
            "c++": "std::copy_if de <algorithm> copie les éléments qui vérifient un prédicat.",
        },
        "code": {
            "python": r'''nombres = [1, 2, 3, 4, 5, 6]
pairs = [n for n in nombres if n % 2 == 0]
print(pairs)  # [2, 4, 6]
# Variante : list(filter(lambda n: n % 2 == 0, nombres))
# Impairs : [n for n in nombres if n % 2 != 0]''',
            "c": r'''#include <stdio.h>

int main(void) {
    int nombres[] = {1, 2, 3, 4, 5, 6};
    int taille = sizeof nombres / sizeof nombres[0];
    for (int i = 0; i < taille; i++) {
        if (nombres[i] % 2 == 0) {
            printf("%d ", nombres[i]);  /* 2 4 6 */
        }
    }
    printf("\n");
    return 0;
}''',
            "java": r'''import java.util.List;
import java.util.stream.Collectors;

public class Pairs {
    public static void main(String[] args) {
        List<Integer> nombres = List.of(1, 2, 3, 4, 5, 6);
        List<Integer> pairs = nombres.stream()
                                     .filter(n -> n % 2 == 0)
                                     .collect(Collectors.toList());
        System.out.println(pairs); // [2, 4, 6]
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>
#include <algorithm>
#include <iterator>

int main() {
    std::vector<int> nombres = {1, 2, 3, 4, 5, 6};
    std::vector<int> pairs;
    std::copy_if(nombres.begin(), nombres.end(), std::back_inserter(pairs),
                 [](int n) { return n % 2 == 0; });
    for (int n : pairs) std::cout << n << " ";  // 2 4 6
    std::cout << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 24
    {
        "id": "echanger_variables",
        "titre": "Échanger le contenu de deux variables",
        "question": "Comment échanger les valeurs de deux variables ?",
        "mots_cles": "échanger, échange, permuter, permutation, swap, intervertir, deux variables, temporaire, valeurs",
        "explication": "L'échange classique passe par une variable temporaire : on sauvegarde a, on copie b dans a, puis on remet la sauvegarde dans b ; pour que l'échange soit visible hors d'une fonction, il faut passer les variables par adresse ou par référence.",
        "notes": {
            "python": "L'affectation multiple a, b = b, a échange sans variable temporaire.",
            "c": "La fonction reçoit des pointeurs (&a, &b) pour modifier les variables de l'appelant.",
            "java": "Java passe les primitifs par valeur : une méthode ne peut pas échanger deux int de l'appelant, on échange donc sur place.",
            "c++": "Le passage par référence (int&) permet à la fonction de modifier les variables de l'appelant ; std::swap existe déjà.",
        },
        "code": {
            "python": r'''a, b = 1, 2
a, b = b, a          # affectation multiple, pas besoin de variable temporaire
print(a, b)          # 2 1

# Version classique avec variable temporaire
tmp = a
a = b
b = tmp''',
            "c": r'''#include <stdio.h>

void echanger(int *x, int *y) {
    int tmp = *x;
    *x = *y;
    *y = tmp;
}

int main(void) {
    int a = 1, b = 2;
    echanger(&a, &b);          /* passage par adresse (pointeurs) */
    printf("%d %d\n", a, b);   /* 2 1 */
    return 0;
}''',
            "java": r'''public class Echanger {
    public static void main(String[] args) {
        int a = 1, b = 2;
        int tmp = a;   // Java passe les primitifs par valeur : on échange sur place
        a = b;
        b = tmp;
        System.out.println(a + " " + b); // 2 1
    }
}''',
            "c++": r'''#include <iostream>
#include <utility>

void echanger(int& x, int& y) {   // passage par référence
    int tmp = x;
    x = y;
    y = tmp;
}

int main() {
    int a = 1, b = 2;
    echanger(a, b);
    std::cout << a << " " << b << std::endl;  // 2 1
    std::swap(a, b);                          // variante de la bibliothèque standard
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 25
    {
        "id": "nombre_aleatoire",
        "titre": "Générer un nombre aléatoire",
        "question": "Comment tirer un nombre aléatoire entre 1 et 6 ?",
        "mots_cles": "aléatoire, hasard, random, tirer, tirage, dé, générer, nombre, entier, graine, seed",
        "explication": "On utilise le générateur pseudo-aléatoire de la bibliothèque standard, initialisé avec une graine (souvent l'heure courante) pour obtenir des tirages différents à chaque exécution, puis on ramène le résultat dans l'intervalle voulu.",
        "notes": {
            "python": "random.randint(a, b) inclut les deux bornes ; random.seed(n) fixe la graine pour des tirages reproductibles.",
            "c": "srand(time(NULL)) ne doit être appelé qu'une seule fois ; rand() % 6 + 1 ramène dans [1, 6].",
            "java": "nextInt(6) renvoie un entier de 0 à 5, d'où le + 1 ; Math.random() renvoie un double dans [0, 1[.",
            "c++": "Le module <random> (mt19937 + distribution) remplace l'ancien rand() du C.",
        },
        "code": {
            "python": r'''import random

de = random.randint(1, 6)        # entier entre 1 et 6 inclus
reel = random.random()           # réel entre 0.0 et 1.0
choix = random.choice(["pile", "face"])
print(de, reel, choix)''',
            "c": r'''#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main(void) {
    srand(time(NULL));                 /* initialiser la graine une seule fois */
    int de = rand() % 6 + 1;           /* entier entre 1 et 6 inclus */
    double reel = (double) rand() / RAND_MAX;
    printf("%d %f\n", de, reel);
    return 0;
}''',
            "java": r'''import java.util.Random;

public class Aleatoire {
    public static void main(String[] args) {
        Random generateur = new Random();
        int de = generateur.nextInt(6) + 1;    // entier entre 1 et 6 inclus
        double reel = generateur.nextDouble();  // réel entre 0.0 et 1.0
        System.out.println(de + " " + reel);    // ou Math.random()
    }
}''',
            "c++": r'''#include <iostream>
#include <random>

int main() {
    std::random_device graine;
    std::mt19937 generateur(graine());
    std::uniform_int_distribution<int> de(1, 6);             // entier entre 1 et 6 inclus
    std::uniform_real_distribution<double> reel(0.0, 1.0);
    std::cout << de(generateur) << " " << reel(generateur) << std::endl;
    return 0;
}''',
        },
    },
]


def generer():
    os.makedirs(DOSSIER, exist_ok=True)
    nb = 0
    for sujet in SUJETS:
        for langage, suffixe in LANGAGES.items():
            explication = sujet["explication"]
            note = sujet.get("notes", {}).get(langage)
            if note:
                explication += " " + note
            contenu = (
                f"Titre : {sujet['titre']}\n"
                f"Langage : {langage}\n"
                f"Question : {sujet['question']}\n"
                f"Mots-clés : {sujet['mots_cles']}\n"
                f"Explication : {explication}\n"
                f"Code :\n"
                f"{sujet['code'][langage].rstrip()}\n"
            )
            chemin = os.path.join(DOSSIER, f"{sujet['id']}_{suffixe}.txt")
            with open(chemin, "w", encoding="utf-8", newline="\n") as f:
                f.write(contenu)
            nb += 1
    print(f"{nb} fiches écrites dans {DOSSIER} ({len(SUJETS)} sujets × {len(LANGAGES)} langages)")


if __name__ == "__main__":
    generer()
