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
    # ================================================================== bases du langage
    # ------------------------------------------------------------------ 26
    {
        "id": "afficher_texte",
        "titre": "Afficher du texte à l'écran (Hello, world)",
        "question": "Comment afficher un message à l'écran ?",
        "mots_cles": "afficher, affichage, écran, message, texte, imprimer, print, printf, println, cout, hello, world, bonjour, sortie, console, premier programme, main, point d'entrée",
        "explication": "Tout programme commence par un point d'entrée ; on y appelle la fonction d'affichage de la bibliothèque standard avec le texte à écrire, suivi d'un retour à la ligne. C'est le premier programme à écrire dans un nouveau langage : il vérifie que l'on sait compiler et exécuter.",
        "notes": {
            "python": "Pas de point d'entrée obligatoire : le fichier est exécuté de haut en bas ; print() ajoute lui-même le retour à la ligne.",
            "c": "Le point d'entrée est la fonction main ; printf vient de <stdio.h> et \\n fait le retour à la ligne. Compiler avec gcc hello.c -o hello.",
            "java": "Le code vit dans une classe ; main est la méthode de départ. Compiler avec javac Hello.java puis lancer java Hello.",
            "c++": "std::cout et std::endl viennent de <iostream> ; compiler avec g++ hello.cpp -o hello.",
        },
        "code": {
            "python": r'''print("Bonjour, monde !")
print("Deux", "valeurs", 42)          # séparées par un espace
print("Sans retour à la ligne", end="")''',
            "c": r'''#include <stdio.h>

int main(void) {
    printf("Bonjour, monde !\n");
    printf("Un entier : %d, un réel : %.2f\n", 42, 3.14159);
    return 0;   /* 0 = tout s'est bien passé */
}''',
            "java": r'''public class Hello {
    public static void main(String[] args) {
        System.out.println("Bonjour, monde !");
        System.out.printf("Un entier : %d, un réel : %.2f%n", 42, 3.14159);
    }
}''',
            "c++": r'''#include <iostream>

int main() {
    std::cout << "Bonjour, monde !" << std::endl;
    std::cout << "Un entier : " << 42 << ", un réel : " << 3.14 << "\n";
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 27
    {
        "id": "variables",
        "titre": "Déclarer des variables et les types de base",
        "question": "Comment déclarer une variable et quels sont les types de base ?",
        "mots_cles": "variable, variables, déclarer, déclaration, type, types, entier, int, réel, float, double, chaîne, string, booléen, bool, boolean, caractère, char, affectation, affecter, valeur, constante",
        "explication": "Une variable est un nom associé à une valeur en mémoire. On la déclare (avec son type dans les langages typés statiquement), on lui affecte une valeur avec =, et on peut la modifier ensuite. Les types de base sont l'entier, le réel, le booléen, le caractère et la chaîne de caractères.",
        "notes": {
            "python": "Le type est déduit de la valeur (typage dynamique) ; type(x) l'affiche. Une constante n'est qu'une convention : NOM_EN_MAJUSCULES.",
            "c": "Le type est obligatoire et fixé à la déclaration ; une chaîne est un tableau de char terminé par \\0 ; le booléen vient de <stdbool.h>. const rend la variable non modifiable.",
            "java": "Le type est obligatoire (ou var depuis Java 10, déduit de la valeur) ; String est une classe, boolean un type primitif ; final déclare une constante.",
            "c++": "auto déduit le type depuis la valeur ; std::string vient de <string> ; const ou constexpr pour une constante.",
        },
        "code": {
            "python": r'''age = 20                 # entier (int)
taille = 1.75            # réel (float)
nom = "Alice"            # chaîne (str)
majeur = True            # booléen (bool)
PI = 3.14159             # constante : par convention, en majuscules

age = age + 1            # une variable peut changer de valeur
print(nom, age, taille, majeur)
print(type(age), type(nom))   # <class 'int'> <class 'str'>''',
            "c": r'''#include <stdio.h>
#include <stdbool.h>

int main(void) {
    int age = 20;                /* entier */
    double taille = 1.75;        /* réel */
    char initiale = 'A';         /* caractère */
    char nom[] = "Alice";        /* chaîne = tableau de caractères */
    bool majeur = true;          /* booléen (stdbool.h) */
    const double PI = 3.14159;   /* constante */

    age = age + 1;               /* une variable peut changer de valeur */
    printf("%s %d %.2f %c %d %.2f\n", nom, age, taille, initiale, majeur, PI);
    return 0;
}''',
            "java": r'''public class Variables {
    public static void main(String[] args) {
        int age = 20;                // entier
        double taille = 1.75;        // réel
        char initiale = 'A';         // caractère
        String nom = "Alice";        // chaîne (objet)
        boolean majeur = true;       // booléen
        final double PI = 3.14159;   // constante
        var ville = "Paris";         // type déduit (String)

        age = age + 1;               // une variable peut changer de valeur
        System.out.println(nom + " " + age + " " + taille + " " + initiale + " " + majeur + " " + ville + " " + PI);
    }
}''',
            "c++": r'''#include <iostream>
#include <string>

int main() {
    int age = 20;                // entier
    double taille = 1.75;        // réel
    char initiale = 'A';         // caractère
    std::string nom = "Alice";   // chaîne
    bool majeur = true;          // booléen
    const double PI = 3.14159;   // constante
    auto ville = std::string("Paris");   // type déduit

    age = age + 1;               // une variable peut changer de valeur
    std::cout << nom << " " << age << " " << taille << " " << initiale << " "
              << std::boolalpha << majeur << " " << ville << " " << PI << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 28
    {
        "id": "lire_clavier",
        "titre": "Lire une valeur saisie au clavier",
        "question": "Comment demander à l'utilisateur de saisir un nombre ou un texte ?",
        "mots_cles": "saisie, saisir, clavier, lire, entrée, input, scanf, scanner, cin, utilisateur, demander, taper, nombre, texte, console, stdin, interactif",
        "explication": "On affiche une invite, puis on lit ce que l'utilisateur tape sur l'entrée standard. La saisie arrive sous forme de texte : pour obtenir un nombre, il faut la convertir (ou utiliser une fonction de lecture typée), et prévoir le cas où la saisie n'est pas valide.",
        "notes": {
            "python": "input() renvoie toujours une chaîne ; int() ou float() la convertissent, et lèvent ValueError si le texte n'est pas un nombre.",
            "c": "scanf lit selon un format (%d, %lf) et attend l'adresse de la variable (&) ; pour une ligne de texte entière, fgets est plus sûr que scanf.",
            "java": "Scanner sur System.in offre nextInt(), nextDouble(), nextLine() ; attention à nextLine() juste après nextInt() (le retour à la ligne reste dans le tampon).",
            "c++": "std::cin >> lit un mot ou un nombre ; std::getline(std::cin, s) lit une ligne entière.",
        },
        "code": {
            "python": r'''nom = input("Votre nom ? ")
age = int(input("Votre âge ? "))        # input() renvoie une chaîne : on convertit
print(f"Bonjour {nom}, vous avez {age} ans.")

try:
    taille = float(input("Votre taille en m ? "))
except ValueError:
    print("Ce n'est pas un nombre.")''',
            "c": r'''#include <stdio.h>

int main(void) {
    char nom[50];
    int age;

    printf("Votre nom ? ");
    scanf("%49s", nom);              /* lit un mot (sans espace) */
    printf("Votre âge ? ");
    if (scanf("%d", &age) != 1) {    /* & : adresse de la variable ; 1 = une valeur lue */
        printf("Ce n'est pas un nombre.\n");
        return 1;
    }
    printf("Bonjour %s, vous avez %d ans.\n", nom, age);
    return 0;
}''',
            "java": r'''import java.util.Scanner;

public class Saisie {
    public static void main(String[] args) {
        Scanner clavier = new Scanner(System.in);
        System.out.print("Votre nom ? ");
        String nom = clavier.nextLine();
        System.out.print("Votre âge ? ");
        int age = clavier.nextInt();
        System.out.println("Bonjour " + nom + ", vous avez " + age + " ans.");
        clavier.close();
    }
}''',
            "c++": r'''#include <iostream>
#include <string>

int main() {
    std::string nom;
    int age;

    std::cout << "Votre nom ? ";
    std::getline(std::cin, nom);        // une ligne entière
    std::cout << "Votre âge ? ";
    if (!(std::cin >> age)) {           // échec si ce n'est pas un nombre
        std::cout << "Ce n'est pas un nombre." << std::endl;
        return 1;
    }
    std::cout << "Bonjour " << nom << ", vous avez " << age << " ans." << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 29
    {
        "id": "condition",
        "titre": "Tester une condition avec if, else if et else",
        "question": "Comment exécuter du code seulement si une condition est vraie ?",
        "mots_cles": "condition, conditions, if, else, elif, sinon, si, alors, test, tester, comparer, comparaison, booléen, vrai, faux, opérateurs logiques, and, or, not, branchement, signe d'un nombre",
        "explication": "L'instruction if évalue une condition (une expression booléenne construite avec les comparaisons ==, !=, <, >, <=, >= et les opérateurs logiques et, ou, non) ; si elle est vraie, le bloc qui suit est exécuté, sinon on passe au else if suivant, ou au else final. Exemple : dire si un nombre est négatif, nul ou positif.",
        "notes": {
            "python": "Les blocs sont délimités par l'indentation ; elif abrège else if ; les opérateurs logiques s'écrivent and, or, not.",
            "c": "La condition est entre parenthèses, le bloc entre accolades ; toute valeur non nulle est vraie ; les opérateurs logiques sont &&, || et !.",
            "java": "La condition doit être un boolean (pas un int) ; opérateurs logiques &&, || et !.",
            "c++": "Comme en C ; le type bool existe nativement et les mots and, or, not sont acceptés à la place de &&, ||, !.",
        },
        "code": {
            "python": r'''n = int(input("Un nombre ? "))

if n < 0:
    print("négatif")
elif n == 0:
    print("nul")
else:
    print("positif")

if n % 2 == 0 and n > 10:       # opérateurs logiques : and, or, not
    print("pair et plus grand que 10")''',
            "c": r'''#include <stdio.h>

int main(void) {
    int n = 7;

    if (n < 0) {
        printf("négatif\n");
    } else if (n == 0) {
        printf("nul\n");
    } else {
        printf("positif\n");
    }

    if (n % 2 == 0 && n > 10) {   /* opérateurs logiques : &&, ||, ! */
        printf("pair et plus grand que 10\n");
    }
    return 0;
}''',
            "java": r'''public class Condition {
    public static void main(String[] args) {
        int n = 7;

        if (n < 0) {
            System.out.println("négatif");
        } else if (n == 0) {
            System.out.println("nul");
        } else {
            System.out.println("positif");
        }

        if (n % 2 == 0 && n > 10) {   // opérateurs logiques : &&, ||, !
            System.out.println("pair et plus grand que 10");
        }
    }
}''',
            "c++": r'''#include <iostream>

int main() {
    int n = 7;

    if (n < 0) {
        std::cout << "négatif" << std::endl;
    } else if (n == 0) {
        std::cout << "nul" << std::endl;
    } else {
        std::cout << "positif" << std::endl;
    }

    if (n % 2 == 0 && n > 10) {   // opérateurs logiques : &&, ||, !
        std::cout << "pair et plus grand que 10" << std::endl;
    }
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 30
    {
        "id": "boucle_for",
        "titre": "Boucle for : répéter un nombre de fois connu",
        "question": "Comment répéter une instruction un nombre de fois donné, par exemple compter de 1 à 10 ?",
        "mots_cles": "boucle, boucles, for, pour, répéter, répétition, itération, itérer, compteur, compter, indice, range, de 1 à 10, parcourir, nombre de fois, incrémenter",
        "explication": "La boucle for exécute un bloc un nombre de fois connu à l'avance : un compteur part d'une valeur initiale, le bloc est exécuté tant que la condition d'arrêt est vraie, puis le compteur est incrémenté. C'est la boucle des parcours de tableaux et des comptages ; pour répéter jusqu'à un événement dont on ignore le nombre de tours, on utilise plutôt while.",
        "notes": {
            "python": "for parcourt une séquence : range(1, 11) produit 1 à 10 (la borne haute est exclue) ; range(10, 0, -2) descend de 2 en 2 ; enumerate() donne l'indice et la valeur.",
            "c": "for (initialisation ; condition ; incrément) ; le compteur peut être déclaré dans le for depuis C99.",
            "java": "Même syntaxe qu'en C ; la boucle for-each (for (int x : tableau)) parcourt une collection sans indice.",
            "c++": "Même syntaxe qu'en C ; la boucle for à intervalle (for (int x : v)) parcourt un conteneur.",
        },
        "code": {
            "python": r'''for i in range(1, 11):          # 1, 2, ..., 10 (11 exclu)
    print(i, end=" ")
print()

for i in range(10, 0, -2):      # 10 8 6 4 2 : pas de -2
    print(i, end=" ")
print()

for indice, lettre in enumerate("abc"):   # parcourir avec l'indice
    print(indice, lettre)''',
            "c": r'''#include <stdio.h>

int main(void) {
    for (int i = 1; i <= 10; i++) {     /* initialisation ; condition ; incrément */
        printf("%d ", i);
    }
    printf("\n");

    for (int i = 10; i > 0; i -= 2) {   /* 10 8 6 4 2 */
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}''',
            "java": r'''public class BoucleFor {
    public static void main(String[] args) {
        for (int i = 1; i <= 10; i++) {     // initialisation ; condition ; incrément
            System.out.print(i + " ");
        }
        System.out.println();

        int[] tableau = {3, 1, 4};
        for (int x : tableau) {             // for-each : chaque élément, sans indice
            System.out.print(x + " ");
        }
        System.out.println();
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>

int main() {
    for (int i = 1; i <= 10; i++) {     // initialisation ; condition ; incrément
        std::cout << i << " ";
    }
    std::cout << std::endl;

    std::vector<int> v = {3, 1, 4};
    for (int x : v) {                   // boucle à intervalle : chaque élément
        std::cout << x << " ";
    }
    std::cout << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 31
    {
        "id": "boucle_while",
        "titre": "Boucle while : répéter tant qu'une condition est vraie",
        "question": "Comment répéter des instructions tant qu'une condition reste vraie ?",
        "mots_cles": "boucle, boucles, while, tant que, tant, répéter, condition, jusqu'à, do while, itération, boucle infinie, arrêt, compteur, sentinelle",
        "explication": "La boucle while teste sa condition avant chaque tour : tant qu'elle est vraie, le bloc est exécuté. On l'utilise quand le nombre de répétitions n'est pas connu d'avance (attendre une saisie correcte, diviser jusqu'à zéro). Il faut que quelque chose dans le bloc finisse par rendre la condition fausse, sinon la boucle est infinie. La variante do while exécute le bloc au moins une fois avant de tester.",
        "notes": {
            "python": "Pas de do while en Python : on écrit while True: avec un break pour sortir.",
            "c": "do { ... } while (condition); teste après le bloc, donc l'exécute au moins une fois.",
            "java": "Comme en C ; la condition doit être un boolean.",
            "c++": "Comme en C.",
        },
        "code": {
            "python": r'''n = 20
while n > 0:               # tant que la condition est vraie
    print(n, end=" ")
    n = n // 2             # 20 10 5 2 1
print()

# équivalent de do while : au moins un tour, puis test
while True:
    reponse = input("Continuer ? (o/n) ")
    if reponse == "n":
        break''',
            "c": r'''#include <stdio.h>

int main(void) {
    int n = 20;
    while (n > 0) {            /* tant que la condition est vraie */
        printf("%d ", n);
        n = n / 2;             /* 20 10 5 2 1 */
    }
    printf("\n");

    int essais = 0;
    do {                       /* exécuté au moins une fois, test après */
        essais++;
    } while (essais < 3);
    printf("%d essais\n", essais);
    return 0;
}''',
            "java": r'''public class BoucleWhile {
    public static void main(String[] args) {
        int n = 20;
        while (n > 0) {            // tant que la condition est vraie
            System.out.print(n + " ");
            n = n / 2;             // 20 10 5 2 1
        }
        System.out.println();

        int essais = 0;
        do {                       // exécuté au moins une fois, test après
            essais++;
        } while (essais < 3);
        System.out.println(essais + " essais");
    }
}''',
            "c++": r'''#include <iostream>

int main() {
    int n = 20;
    while (n > 0) {            // tant que la condition est vraie
        std::cout << n << " ";
        n = n / 2;             // 20 10 5 2 1
    }
    std::cout << std::endl;

    int essais = 0;
    do {                       // exécuté au moins une fois, test après
        essais++;
    } while (essais < 3);
    std::cout << essais << " essais" << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 32
    {
        "id": "boucle_imbriquee",
        "titre": "Boucles imbriquées (table de multiplication)",
        "question": "Comment afficher une table de multiplication avec deux boucles imbriquées ?",
        "mots_cles": "boucles imbriquées, imbriquer, imbriquée, imbriquées, double boucle, table de multiplication, grille, matrice, lignes, colonnes, deux dimensions",
        "explication": "Une boucle placée dans une autre : pour chaque tour de la boucle externe (une ligne), la boucle interne parcourt toutes les colonnes. Le nombre total de tours est le produit des deux ; c'est le schéma pour parcourir une grille, une matrice ou comparer chaque paire d'éléments.",
        "notes": {
            "python": "print(..., end='') évite le retour à la ligne entre les colonnes ; le print() vide termine la ligne.",
            "c": "%4d réserve 4 caractères pour aligner les colonnes.",
            "java": "printf avec %4d aligne les colonnes.",
            "c++": "std::setw(4) de <iomanip> aligne les colonnes.",
        },
        "code": {
            "python": r'''for ligne in range(1, 6):            # boucle externe : les lignes
    for colonne in range(1, 6):      # boucle interne : les colonnes
        print(f"{ligne * colonne:4d}", end="")
    print()                          # fin de la ligne''',
            "c": r'''#include <stdio.h>

int main(void) {
    for (int ligne = 1; ligne <= 5; ligne++) {           /* boucle externe */
        for (int colonne = 1; colonne <= 5; colonne++) { /* boucle interne */
            printf("%4d", ligne * colonne);
        }
        printf("\n");                                    /* fin de la ligne */
    }
    return 0;
}''',
            "java": r'''public class Table {
    public static void main(String[] args) {
        for (int ligne = 1; ligne <= 5; ligne++) {           // boucle externe
            for (int colonne = 1; colonne <= 5; colonne++) { // boucle interne
                System.out.printf("%4d", ligne * colonne);
            }
            System.out.println();                            // fin de la ligne
        }
    }
}''',
            "c++": r'''#include <iostream>
#include <iomanip>

int main() {
    for (int ligne = 1; ligne <= 5; ligne++) {           // boucle externe
        for (int colonne = 1; colonne <= 5; colonne++) { // boucle interne
            std::cout << std::setw(4) << ligne * colonne;
        }
        std::cout << std::endl;                          // fin de la ligne
    }
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 33
    {
        "id": "break_continue",
        "titre": "Sortir d'une boucle ou sauter un tour (break, continue)",
        "question": "Comment arrêter une boucle avant la fin ou passer directement au tour suivant ?",
        "mots_cles": "break, continue, sortir, quitter, arrêter, interrompre, sauter, passer, tour suivant, boucle, itération, condition d'arrêt",
        "explication": "break interrompt immédiatement la boucle en cours ; continue abandonne le tour courant et passe directement au suivant. On s'en sert pour arrêter une recherche dès qu'on a trouvé, ou pour ignorer certaines valeurs sans imbriquer de if.",
        "notes": {
            "python": "Une boucle for ou while peut avoir un else, exécuté seulement si aucun break n'a eu lieu.",
            "c": "break ne sort que de la boucle la plus interne ; pour sortir de plusieurs niveaux, on utilise un drapeau (ou goto).",
            "java": "Une étiquette (exterieur:) suivie de break exterieur; permet de sortir de plusieurs boucles imbriquées.",
            "c++": "Comme en C ; break sert aussi à terminer un cas de switch.",
        },
        "code": {
            "python": r'''for n in range(1, 11):
    if n % 2 == 0:
        continue          # nombre pair : on passe au suivant
    if n > 7:
        break             # on arrête tout dès que n dépasse 7
    print(n, end=" ")     # 1 3 5 7
print()''',
            "c": r'''#include <stdio.h>

int main(void) {
    for (int n = 1; n <= 10; n++) {
        if (n % 2 == 0) {
            continue;     /* nombre pair : on passe au suivant */
        }
        if (n > 7) {
            break;        /* on arrête tout dès que n dépasse 7 */
        }
        printf("%d ", n); /* 1 3 5 7 */
    }
    printf("\n");
    return 0;
}''',
            "java": r'''public class BreakContinue {
    public static void main(String[] args) {
        for (int n = 1; n <= 10; n++) {
            if (n % 2 == 0) {
                continue;     // nombre pair : on passe au suivant
            }
            if (n > 7) {
                break;        // on arrête tout dès que n dépasse 7
            }
            System.out.print(n + " ");   // 1 3 5 7
        }
        System.out.println();
    }
}''',
            "c++": r'''#include <iostream>

int main() {
    for (int n = 1; n <= 10; n++) {
        if (n % 2 == 0) {
            continue;     // nombre pair : on passe au suivant
        }
        if (n > 7) {
            break;        // on arrête tout dès que n dépasse 7
        }
        std::cout << n << " ";   // 1 3 5 7
    }
    std::cout << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 34
    {
        "id": "fonction",
        "titre": "Définir et appeler une fonction",
        "question": "Comment écrire une fonction avec des paramètres et une valeur de retour ?",
        "mots_cles": "fonction, fonctions, définir, déclarer, appeler, appel, paramètre, paramètres, argument, arguments, valeur de retour, return, retourner, renvoyer, méthode, procédure, void, réutiliser, découper, sous-programme",
        "explication": "Une fonction regroupe des instructions sous un nom pour les réutiliser : on la définit une fois avec ses paramètres (les valeurs qu'elle reçoit) et son résultat (renvoyé par return), puis on l'appelle autant de fois qu'on veut. Une fonction sans résultat sert seulement à son effet (afficher, modifier). Exemple : aire d'un rectangle et message de bienvenue.",
        "notes": {
            "python": "def définit la fonction ; un paramètre peut avoir une valeur par défaut ; sans return, la fonction renvoie None.",
            "c": "Le type de retour et celui de chaque paramètre sont obligatoires ; void signifie « ne renvoie rien » ; une fonction doit être déclarée avant son premier appel (prototype ou définition plus haut).",
            "java": "Une fonction est une méthode d'une classe ; static permet de l'appeler sans créer d'objet.",
            "c++": "Comme en C, avec en plus les valeurs par défaut des paramètres et la surcharge (plusieurs fonctions du même nom).",
        },
        "code": {
            "python": r'''def aire_rectangle(largeur, hauteur):     # deux paramètres
    return largeur * hauteur              # valeur de retour

def saluer(nom="inconnu"):                # valeur par défaut, pas de retour
    print("Bonjour", nom)

print(aire_rectangle(3, 4))   # appel : 12
saluer("Alice")
saluer()                      # Bonjour inconnu''',
            "c": r'''#include <stdio.h>

int aire_rectangle(int largeur, int hauteur) {   /* type de retour, paramètres typés */
    return largeur * hauteur;
}

void saluer(const char *nom) {                   /* void : ne renvoie rien */
    printf("Bonjour %s\n", nom);
}

int main(void) {
    printf("%d\n", aire_rectangle(3, 4));        /* appel : 12 */
    saluer("Alice");
    return 0;
}''',
            "java": r'''public class Fonctions {
    static int aireRectangle(int largeur, int hauteur) {   // méthode statique avec retour
        return largeur * hauteur;
    }

    static void saluer(String nom) {                       // void : ne renvoie rien
        System.out.println("Bonjour " + nom);
    }

    public static void main(String[] args) {
        System.out.println(aireRectangle(3, 4));           // appel : 12
        saluer("Alice");
    }
}''',
            "c++": r'''#include <iostream>
#include <string>

int aire_rectangle(int largeur, int hauteur) {      // type de retour, paramètres typés
    return largeur * hauteur;
}

void saluer(const std::string& nom = "inconnu") {   // valeur par défaut, pas de retour
    std::cout << "Bonjour " << nom << std::endl;
}

int main() {
    std::cout << aire_rectangle(3, 4) << std::endl;  // appel : 12
    saluer("Alice");
    saluer();                                        // Bonjour inconnu
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 35
    {
        "id": "recursivite",
        "titre": "Écrire une fonction récursive",
        "question": "Comment écrire une fonction qui s'appelle elle-même ?",
        "mots_cles": "récursivité, récursif, récursive, récursion, recursion, s'appelle elle-même, cas de base, cas d'arrêt, appel récursif, pile, compte à rebours, somme des entiers",
        "explication": "Une fonction récursive résout un problème en s'appelant elle-même sur un problème plus petit. Elle a toujours un cas de base (la condition d'arrêt, où l'on répond sans nouvel appel) et un cas récursif qui se rapproche du cas de base ; sans cas de base, les appels s'empilent jusqu'au débordement de pile. Exemple : compte à rebours et somme des entiers de 1 à n.",
        "notes": {
            "python": "La profondeur de récursion est limitée (environ 1000 appels par défaut ; sys.setrecursionlimit la change).",
            "c": "Chaque appel occupe de la place sur la pile ; une boucle est souvent préférable pour de grandes valeurs de n.",
            "java": "Une récursion trop profonde lève StackOverflowError.",
            "c++": "Comme en C ; le compilateur peut parfois transformer une récursion terminale en boucle.",
        },
        "code": {
            "python": r'''def compte_a_rebours(n):
    if n == 0:                    # cas de base : on s'arrête
        print("Partez !")
        return
    print(n)
    compte_a_rebours(n - 1)       # cas récursif : problème plus petit

def somme_jusqua(n):
    if n == 0:
        return 0                  # cas de base
    return n + somme_jusqua(n - 1)

compte_a_rebours(3)               # 3 2 1 Partez !
print(somme_jusqua(10))           # 55''',
            "c": r'''#include <stdio.h>

void compte_a_rebours(int n) {
    if (n == 0) {                 /* cas de base : on s'arrête */
        printf("Partez !\n");
        return;
    }
    printf("%d\n", n);
    compte_a_rebours(n - 1);      /* cas récursif : problème plus petit */
}

int somme_jusqua(int n) {
    if (n == 0) {
        return 0;                 /* cas de base */
    }
    return n + somme_jusqua(n - 1);
}

int main(void) {
    compte_a_rebours(3);          /* 3 2 1 Partez ! */
    printf("%d\n", somme_jusqua(10));   /* 55 */
    return 0;
}''',
            "java": r'''public class Recursivite {
    static void compteARebours(int n) {
        if (n == 0) {                 // cas de base : on s'arrête
            System.out.println("Partez !");
            return;
        }
        System.out.println(n);
        compteARebours(n - 1);        // cas récursif : problème plus petit
    }

    static int sommeJusqua(int n) {
        if (n == 0) {
            return 0;                 // cas de base
        }
        return n + sommeJusqua(n - 1);
    }

    public static void main(String[] args) {
        compteARebours(3);            // 3 2 1 Partez !
        System.out.println(sommeJusqua(10));   // 55
    }
}''',
            "c++": r'''#include <iostream>

void compte_a_rebours(int n) {
    if (n == 0) {                 // cas de base : on s'arrête
        std::cout << "Partez !" << std::endl;
        return;
    }
    std::cout << n << std::endl;
    compte_a_rebours(n - 1);      // cas récursif : problème plus petit
}

int somme_jusqua(int n) {
    if (n == 0) {
        return 0;                 // cas de base
    }
    return n + somme_jusqua(n - 1);
}

int main() {
    compte_a_rebours(3);          // 3 2 1 Partez !
    std::cout << somme_jusqua(10) << std::endl;   // 55
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 36
    {
        "id": "tableau",
        "titre": "Créer et parcourir un tableau (liste)",
        "question": "Comment créer un tableau, accéder à un élément par son indice et connaître sa taille ?",
        "mots_cles": "tableau, tableaux, liste, array, vector, arraylist, créer, déclarer, indice, index, élément, accès, taille, longueur, length, len, size, ajouter, append, parcourir, case, collection",
        "explication": "Un tableau range plusieurs valeurs du même type sous un seul nom ; chaque valeur a un indice qui commence à 0, et le dernier indice vaut taille moins 1. On lit ou modifie une case avec tableau[i], on obtient la taille avec la fonction dédiée, et on parcourt toutes les cases avec une boucle. Accéder hors des bornes est une erreur.",
        "notes": {
            "python": "La liste est dynamique : append() ajoute à la fin, len() donne la taille, les indices négatifs comptent depuis la fin (liste[-1]).",
            "c": "La taille est fixée à la déclaration et le tableau ne la connaît pas : sizeof(t) / sizeof(t[0]) la calcule dans la fonction où il est déclaré ; aucune vérification des bornes.",
            "java": "Taille fixe (tableau.length) ; pour une taille variable, ArrayList<Integer> avec add(), get(i) et size().",
            "c++": "std::vector est le tableau dynamique (push_back, size ; at(i) vérifie les bornes) ; std::array pour une taille fixe.",
        },
        "code": {
            "python": r'''notes = [12, 15, 9]          # création
notes.append(18)             # ajout en fin : [12, 15, 9, 18]
print(notes[0], notes[-1])   # premier (indice 0) et dernier élément : 12 18
notes[1] = 16                # modification
print(len(notes))            # taille : 4

for i in range(len(notes)):  # parcours par indice
    print(i, notes[i])
for n in notes:              # parcours direct des valeurs
    print(n)''',
            "c": r'''#include <stdio.h>

int main(void) {
    int notes[4] = {12, 15, 9, 18};                 /* taille fixée à la déclaration */
    int taille = sizeof(notes) / sizeof(notes[0]);  /* 4 */

    printf("%d %d\n", notes[0], notes[taille - 1]); /* premier et dernier : 12 18 */
    notes[1] = 16;                                  /* modification */

    for (int i = 0; i < taille; i++) {              /* parcours par indice */
        printf("%d : %d\n", i, notes[i]);
    }
    return 0;
}''',
            "java": r'''import java.util.ArrayList;

public class Tableau {
    public static void main(String[] args) {
        int[] notes = {12, 15, 9, 18};                     // taille fixe
        System.out.println(notes[0] + " " + notes[notes.length - 1]);   // 12 18
        notes[1] = 16;                                     // modification

        for (int i = 0; i < notes.length; i++) {           // parcours par indice
            System.out.println(i + " : " + notes[i]);
        }

        ArrayList<Integer> liste = new ArrayList<>();      // taille variable
        liste.add(12);
        liste.add(15);
        System.out.println(liste.get(0) + " " + liste.size());   // 12 2
    }
}''',
            "c++": r'''#include <iostream>
#include <vector>

int main() {
    std::vector<int> notes = {12, 15, 9};        // tableau dynamique
    notes.push_back(18);                         // ajout en fin
    std::cout << notes[0] << " " << notes.back() << std::endl;   // 12 18
    notes[1] = 16;                               // modification
    std::cout << notes.size() << std::endl;      // taille : 4

    for (size_t i = 0; i < notes.size(); i++) {  // parcours par indice
        std::cout << i << " : " << notes[i] << std::endl;
    }
    for (int n : notes) {                        // parcours direct des valeurs
        std::cout << n << " ";
    }
    std::cout << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 37
    {
        "id": "dictionnaire",
        "titre": "Dictionnaire : associer des clés à des valeurs",
        "question": "Comment stocker des paires clé et valeur et retrouver une valeur à partir de sa clé ?",
        "mots_cles": "dictionnaire, dict, map, hashmap, table associative, table de hachage, clé, clés, valeur, clé valeur, associer, association, annuaire, rechercher par clé, unordered_map",
        "explication": "Un dictionnaire (ou table associative) associe à chaque clé une valeur, sans passer par des indices : on ajoute ou modifie avec dictionnaire[clé] = valeur, on relit avec dictionnaire[clé], on teste la présence d'une clé et on parcourt les paires. La recherche par clé est très rapide grâce au hachage. Exemple : un annuaire nom vers âge.",
        "notes": {
            "python": "dict est intégré au langage ; get(clé, défaut) évite l'erreur si la clé manque ; l'ordre d'insertion est conservé.",
            "c": "Le C n'a pas de dictionnaire dans sa bibliothèque standard : on le simule avec un tableau de structures parcouru en séquence (ou une table de hachage à écrire soi-même).",
            "java": "HashMap<K, V> de java.util : put, get, containsKey, entrySet pour parcourir ; TreeMap garde les clés triées.",
            "c++": "std::map garde les clés triées, std::unordered_map utilise le hachage ; find() teste la présence sans créer la clé.",
        },
        "code": {
            "python": r'''ages = {"Alice": 30, "Bob": 25}      # création
ages["Chloé"] = 35                   # ajout
ages["Bob"] = 26                     # modification
print(ages["Alice"])                 # lecture : 30
print("Bob" in ages)                 # présence d'une clé : True
print(ages.get("Zoé", 0))            # valeur par défaut si absente : 0

for nom, age in ages.items():        # parcours des paires
    print(nom, age)''',
            "c": r'''#include <stdio.h>
#include <string.h>

/* Pas de dictionnaire en C standard : un tableau de paires parcouru en séquence */
struct Paire { char cle[20]; int valeur; };

int chercher(struct Paire table[], int n, const char *cle) {
    for (int i = 0; i < n; i++) {
        if (strcmp(table[i].cle, cle) == 0) {
            return table[i].valeur;
        }
    }
    return -1;   /* clé absente */
}

int main(void) {
    struct Paire ages[] = {{"Alice", 30}, {"Bob", 25}, {"Chloé", 35}};
    int n = 3;
    printf("%d\n", chercher(ages, n, "Alice"));   /* 30 */
    printf("%d\n", chercher(ages, n, "Zoé"));     /* -1 */
    return 0;
}''',
            "java": r'''import java.util.HashMap;
import java.util.Map;

public class Dictionnaire {
    public static void main(String[] args) {
        Map<String, Integer> ages = new HashMap<>();
        ages.put("Alice", 30);                     // ajout
        ages.put("Bob", 25);
        ages.put("Bob", 26);                       // modification
        System.out.println(ages.get("Alice"));     // lecture : 30
        System.out.println(ages.containsKey("Bob"));       // présence : true
        System.out.println(ages.getOrDefault("Zoé", 0));   // défaut si absente : 0

        for (Map.Entry<String, Integer> e : ages.entrySet()) {   // parcours des paires
            System.out.println(e.getKey() + " " + e.getValue());
        }
    }
}''',
            "c++": r'''#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, int> ages = {{"Alice", 30}, {"Bob", 25}};
    ages["Chloé"] = 35;                          // ajout
    ages["Bob"] = 26;                            // modification
    std::cout << ages["Alice"] << std::endl;     // lecture : 30
    std::cout << (ages.find("Zoé") != ages.end()) << std::endl;   // présence : 0 (faux)

    for (const auto& [nom, age] : ages) {        // parcours des paires (clés triées)
        std::cout << nom << " " << age << std::endl;
    }
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 38
    {
        "id": "switch",
        "titre": "Choix multiple avec switch (match)",
        "question": "Comment choisir entre plusieurs cas selon la valeur d'une variable, par exemple un menu ?",
        "mots_cles": "switch, case, match, choix multiple, cas, menu, sélection, selon, aiguillage, default, plusieurs cas, jour de la semaine",
        "explication": "Quand une variable peut prendre plusieurs valeurs connues, une cascade de if devient lourde : switch compare la valeur à chaque case et exécute le bloc correspondant, avec un cas default pour toutes les autres valeurs. Exemple : afficher le nom du jour à partir de son numéro.",
        "notes": {
            "python": "match ... case existe depuis Python 3.10 (case _ est le cas par défaut) ; avant, on utilise if ... elif ou un dictionnaire.",
            "c": "Sans break, l'exécution continue dans le case suivant (fall-through) ; switch n'accepte que des entiers ou des char.",
            "java": "Depuis Java 14, la forme case 1 -> ... évite les break ; switch accepte aussi les String et les enum.",
            "c++": "Comme en C : break obligatoire pour ne pas enchaîner les cas.",
        },
        "code": {
            "python": r'''jour = 3

match jour:                       # Python 3.10+
    case 1:
        print("lundi")
    case 2:
        print("mardi")
    case 3:
        print("mercredi")
    case 6 | 7:                   # plusieurs valeurs pour un même cas
        print("week-end")
    case _:                       # cas par défaut
        print("jour inconnu")''',
            "c": r'''#include <stdio.h>

int main(void) {
    int jour = 3;

    switch (jour) {
        case 1:  printf("lundi\n");    break;   /* break : sinon on enchaîne le cas suivant */
        case 2:  printf("mardi\n");    break;
        case 3:  printf("mercredi\n"); break;
        case 6:
        case 7:  printf("week-end\n"); break;   /* deux valeurs pour un même cas */
        default: printf("jour inconnu\n");
    }
    return 0;
}''',
            "java": r'''public class Switch {
    public static void main(String[] args) {
        int jour = 3;

        switch (jour) {                     // forme « flèche » (Java 14+) : pas de break
            case 1 -> System.out.println("lundi");
            case 2 -> System.out.println("mardi");
            case 3 -> System.out.println("mercredi");
            case 6, 7 -> System.out.println("week-end");
            default -> System.out.println("jour inconnu");
        }
    }
}''',
            "c++": r'''#include <iostream>

int main() {
    int jour = 3;

    switch (jour) {
        case 1:  std::cout << "lundi\n";    break;   // break : sinon on enchaîne le cas suivant
        case 2:  std::cout << "mardi\n";    break;
        case 3:  std::cout << "mercredi\n"; break;
        case 6:
        case 7:  std::cout << "week-end\n"; break;   // deux valeurs pour un même cas
        default: std::cout << "jour inconnu\n";
    }
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 39
    {
        "id": "operateurs",
        "titre": "Opérateurs arithmétiques, division entière et modulo",
        "question": "Comment faire les calculs de base : addition, division entière, reste (modulo), incrémentation ?",
        "mots_cles": "opérateur, opérateurs, arithmétique, calcul, calculer, addition, soustraction, multiplication, division, division entière, quotient, reste, modulo, incrémenter, incrémentation, décrémenter, priorité, parenthèses",
        "explication": "Les opérateurs arithmétiques sont + - * / et % (le reste de la division entière). Selon le langage, la division de deux entiers donne un entier (le quotient) ou un réel ; le modulo sert à tester la parité ou à revenir dans un intervalle. Les raccourcis += et ++ modifient une variable sur place, et les parenthèses fixent la priorité des calculs.",
        "notes": {
            "python": "/ donne toujours un réel, // est la division entière, ** la puissance ; il n'y a pas de ++ (on écrit += 1).",
            "c": "Entre deux int, / tronque (7 / 2 vaut 3) ; il suffit qu'un opérande soit double pour une division réelle ; ++ et -- existent en préfixe et en suffixe.",
            "java": "Comme en C : 7 / 2 vaut 3, 7 / 2.0 vaut 3.5 ; Math.pow pour la puissance.",
            "c++": "Comme en C ; std::pow de <cmath> pour la puissance.",
        },
        "code": {
            "python": r'''a, b = 7, 2
print(a + b, a - b, a * b)   # 9 5 14
print(a / b)                 # 3.5  : division réelle
print(a // b)                # 3    : division entière (quotient)
print(a % b)                 # 1    : reste (modulo)
print(a ** b)                # 49   : puissance

a += 1                       # a = a + 1  (pas de ++ en Python)
print(a, (a + b) * 2)        # 8 20 : les parenthèses fixent la priorité''',
            "c": r'''#include <stdio.h>

int main(void) {
    int a = 7, b = 2;
    printf("%d %d %d\n", a + b, a - b, a * b);   /* 9 5 14 */
    printf("%d\n", a / b);                       /* 3   : division entière entre deux int */
    printf("%f\n", (double) a / b);              /* 3.5 : division réelle */
    printf("%d\n", a % b);                       /* 1   : reste (modulo) */

    a++;                                         /* a = a + 1 */
    a += 2;                                      /* a = a + 2 */
    printf("%d %d\n", a, (a + b) * 2);           /* 10 24 : les parenthèses fixent la priorité */
    return 0;
}''',
            "java": r'''public class Operateurs {
    public static void main(String[] args) {
        int a = 7, b = 2;
        System.out.println((a + b) + " " + (a - b) + " " + a * b);   // 9 5 14
        System.out.println(a / b);              // 3   : division entière entre deux int
        System.out.println((double) a / b);     // 3.5 : division réelle
        System.out.println(a % b);              // 1   : reste (modulo)
        System.out.println(Math.pow(a, b));     // 49.0 : puissance

        a++;                                    // a = a + 1
        a += 2;                                 // a = a + 2
        System.out.println(a + " " + (a + b) * 2);   // 10 24 : les parenthèses fixent la priorité
    }
}''',
            "c++": r'''#include <iostream>
#include <cmath>

int main() {
    int a = 7, b = 2;
    std::cout << a + b << " " << a - b << " " << a * b << std::endl;   // 9 5 14
    std::cout << a / b << std::endl;                        // 3   : division entière entre deux int
    std::cout << static_cast<double>(a) / b << std::endl;   // 3.5 : division réelle
    std::cout << a % b << std::endl;                        // 1   : reste (modulo)
    std::cout << std::pow(a, b) << std::endl;               // 49  : puissance

    a++;                                                    // a = a + 1
    a += 2;                                                 // a = a + 2
    std::cout << a << " " << (a + b) * 2 << std::endl;      // 10 24 : les parenthèses fixent la priorité
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 40
    {
        "id": "concatenation",
        "titre": "Concaténer et formater des chaînes de caractères",
        "question": "Comment assembler du texte et des nombres dans une même chaîne ?",
        "mots_cles": "concaténer, concaténation, assembler, joindre, coller, chaîne, chaînes, texte, formater, format, formatage, f-string, printf, interpolation, entier vers chaîne, str, to_string, message, join",
        "explication": "Concaténer, c'est mettre bout à bout des chaînes ; pour y insérer un nombre, il faut soit le convertir en texte, soit utiliser une fonction de formatage qui décrit le résultat avec des emplacements (%d, {}) et permet aussi de fixer le nombre de décimales ou la largeur.",
        "notes": {
            "python": "L'opérateur + refuse de mélanger str et int : on convertit avec str() ou, mieux, on utilise une f-string comme f'{x:.2f}'.",
            "c": "Il n'y a pas d'opérateur + sur les chaînes : strcat concatène dans un tableau assez grand, snprintf formate dans un tampon.",
            "java": "+ convertit automatiquement les nombres en texte ; String.format et printf suivent la syntaxe de C ; StringBuilder pour de nombreuses concaténations.",
            "c++": "+ fonctionne entre std::string ; std::to_string convertit un nombre ; std::ostringstream (ou std::format en C++20) pour formater.",
        },
        "code": {
            "python": r'''nom = "Alice"
age = 30
prix = 3.14159

message = "Bonjour " + nom + ", " + str(age) + " ans"   # str() : nombre vers texte
print(message)
print(f"Bonjour {nom}, {age} ans, prix {prix:.2f} €")     # f-string, 2 décimales
print("-".join(["a", "b", "c"]))                          # a-b-c''',
            "c": r'''#include <stdio.h>
#include <string.h>

int main(void) {
    char message[100] = "Bonjour ";
    strcat(message, "Alice");                  /* concaténation dans le tableau */
    strcat(message, ", ");

    char age[20];
    snprintf(age, sizeof(age), "%d ans", 30);  /* nombre vers texte formaté */
    strcat(message, age);
    printf("%s\n", message);

    printf("prix %.2f €\n", 3.14159);          /* formatage direct, 2 décimales */
    return 0;
}''',
            "java": r'''public class Concatenation {
    public static void main(String[] args) {
        String nom = "Alice";
        int age = 30;
        double prix = 3.14159;

        String message = "Bonjour " + nom + ", " + age + " ans";   // + convertit les nombres
        System.out.println(message);
        System.out.println(String.format("prix %.2f €", prix));   // 2 décimales
        System.out.println(String.join("-", "a", "b", "c"));       // a-b-c
    }
}''',
            "c++": r'''#include <iostream>
#include <string>
#include <sstream>
#include <iomanip>

int main() {
    std::string nom = "Alice";
    int age = 30;
    double prix = 3.14159;

    std::string message = "Bonjour " + nom + ", " + std::to_string(age) + " ans";
    std::cout << message << std::endl;

    std::ostringstream flux;                              // formatage dans un flux
    flux << "prix " << std::fixed << std::setprecision(2) << prix << " €";
    std::cout << flux.str() << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 41
    {
        "id": "commentaires",
        "titre": "Écrire des commentaires dans le code",
        "question": "Comment mettre un commentaire dans le code ?",
        "mots_cles": "commentaire, commentaires, commenter, annoter, annotation, documentation, documenter, docstring, javadoc, remarque, ignoré, désactiver du code",
        "explication": "Un commentaire est un texte ignoré par le compilateur ou l'interpréteur : il explique le pourquoi du code aux humains, documente une fonction ou désactive temporairement une ligne. Il existe des commentaires de fin de ligne et des commentaires de bloc sur plusieurs lignes.",
        "notes": {
            "python": "# jusqu'à la fin de la ligne ; une chaîne placée en tête d'une fonction est sa docstring, affichée par help().",
            "c": "/* ... */ pour un bloc, // pour la fin de ligne (depuis C99) ; les commentaires de bloc ne s'imbriquent pas.",
            "java": "// et /* ... */ comme en C ; /** ... */ est un commentaire Javadoc, exploité par l'outil de documentation.",
            "c++": "// et /* ... */ comme en C.",
        },
        "code": {
            "python": r'''# Un commentaire sur une ligne : ignoré par l'interpréteur
x = 1  # commentaire en fin de ligne

def carre(n):
    """Docstring : documente la fonction (help(carre) l'affiche)."""
    return n * n

# print("cette ligne est désactivée")
print(carre(x))''',
            "c": r'''#include <stdio.h>

/* Un commentaire de bloc : peut s'étendre
   sur plusieurs lignes */
int main(void) {
    int x = 1;   // commentaire de fin de ligne (C99)
    /* printf("cette ligne est désactivée\n"); */
    printf("%d\n", x);
    return 0;
}''',
            "java": r'''/**
 * Commentaire de documentation (Javadoc) : décrit la classe ou la méthode.
 */
public class Commentaires {
    /* Commentaire de bloc
       sur plusieurs lignes */
    public static void main(String[] args) {
        int x = 1;   // commentaire de fin de ligne
        // System.out.println("cette ligne est désactivée");
        System.out.println(x);
    }
}''',
            "c++": r'''#include <iostream>

/* Un commentaire de bloc : peut s'étendre
   sur plusieurs lignes */
int main() {
    int x = 1;   // commentaire de fin de ligne
    // std::cout << "cette ligne est désactivée";
    std::cout << x << std::endl;
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 42
    {
        "id": "structure",
        "titre": "Regrouper des données dans une structure ou une classe",
        "question": "Comment créer un type avec plusieurs champs, par exemple une personne avec un nom et un âge ?",
        "mots_cles": "structure, struct, classe, class, objet, champ, champs, attribut, attributs, enregistrement, record, type personnalisé, constructeur, méthode, instance, objet, programmation orientée objet",
        "explication": "Une structure (ou une classe) regroupe sous un seul type plusieurs champs de types différents ; on crée ensuite des valeurs de ce type et on accède à chaque champ avec le point. Une classe ajoute des méthodes, c'est-à-dire des fonctions qui agissent sur les champs de l'objet.",
        "notes": {
            "python": "class définit le type ; __init__ est le constructeur et self désigne l'objet courant ; @dataclass génère __init__ et __repr__ automatiquement.",
            "c": "struct ne contient que des champs, pas de méthodes : on écrit des fonctions qui reçoivent la structure (ou un pointeur dessus, accès avec ->).",
            "java": "Tout est classe ; les champs sont souvent privés avec des accesseurs ; record Personne(String nom, int age) (Java 16) génère constructeur, accesseurs et toString.",
            "c++": "struct et class sont identiques à la visibilité par défaut près (public pour struct) ; le constructeur porte le nom de la classe.",
        },
        "code": {
            "python": r'''class Personne:
    def __init__(self, nom, age):     # constructeur
        self.nom = nom                # champs (attributs)
        self.age = age

    def se_presenter(self):           # méthode
        print(f"Je suis {self.nom}, {self.age} ans")

p = Personne("Alice", 30)             # création d'un objet
p.age += 1                            # accès à un champ
p.se_presenter()                      # Je suis Alice, 31 ans''',
            "c": r'''#include <stdio.h>
#include <string.h>

struct Personne {          /* type avec plusieurs champs */
    char nom[50];
    int age;
};

void se_presenter(const struct Personne *p) {   /* pas de méthode : une fonction */
    printf("Je suis %s, %d ans\n", p->nom, p->age);
}

int main(void) {
    struct Personne p;
    strcpy(p.nom, "Alice");
    p.age = 30;
    p.age += 1;            /* accès à un champ */
    se_presenter(&p);      /* Je suis Alice, 31 ans */
    return 0;
}''',
            "java": r'''public class Personne {
    private String nom;                     // champs
    private int age;

    public Personne(String nom, int age) {  // constructeur
        this.nom = nom;
        this.age = age;
    }

    public void sePresenter() {             // méthode
        System.out.println("Je suis " + nom + ", " + age + " ans");
    }

    public static void main(String[] args) {
        Personne p = new Personne("Alice", 30);   // création d'un objet
        p.age += 1;                               // accès à un champ (même classe)
        p.sePresenter();                          // Je suis Alice, 31 ans
    }
}''',
            "c++": r'''#include <iostream>
#include <string>

struct Personne {                          // champs publics par défaut
    std::string nom;
    int age;

    Personne(std::string n, int a) : nom(n), age(a) {}   // constructeur

    void se_presenter() const {            // méthode
        std::cout << "Je suis " << nom << ", " << age << " ans" << std::endl;
    }
};

int main() {
    Personne p("Alice", 30);               // création d'un objet
    p.age += 1;                            // accès à un champ
    p.se_presenter();                      // Je suis Alice, 31 ans
    return 0;
}''',
        },
    },
    # ------------------------------------------------------------------ 43
    {
        "id": "gestion_erreurs",
        "titre": "Gérer une erreur (exception ou code de retour)",
        "question": "Comment empêcher le programme de planter quand une opération échoue, par exemple une division par zéro ?",
        "mots_cles": "erreur, erreurs, exception, exceptions, try, except, catch, finally, throw, raise, gérer, capturer, lever, planter, plantage, division par zéro, code de retour, errno, robuste",
        "explication": "Une opération peut échouer (division par zéro, texte qui n'est pas un nombre, fichier absent). Les langages à exceptions signalent l'échec en levant une exception que l'appelant capture dans un bloc try catch pour réagir sans arrêter le programme ; le C, lui, renvoie un code de retour ou une valeur spéciale que l'on doit tester après chaque appel.",
        "notes": {
            "python": "try / except ValueError / else / finally ; raise lève une exception ; capturer Exception tout court masque les vraies erreurs.",
            "c": "Pas d'exceptions : on teste la valeur de retour (NULL, -1, 0) et errno ; perror affiche le message d'erreur système.",
            "java": "Les exceptions vérifiées (IOException) doivent être capturées ou déclarées avec throws ; ArithmeticException pour la division entière par zéro.",
            "c++": "try / catch avec des types (std::exception, std::invalid_argument) ; throw lève ; catch (...) attrape tout.",
        },
        "code": {
            "python": r'''def diviser(a, b):
    if b == 0:
        raise ValueError("division par zéro")   # lever une exception
    return a / b

try:
    n = int(input("Un nombre ? "))       # peut lever ValueError
    print(diviser(10, n))
except ValueError as e:                  # capturer l'erreur
    print("Erreur :", e)
finally:                                 # exécuté dans tous les cas
    print("fin")''',
            "c": r'''#include <stdio.h>
#include <errno.h>

/* Pas d'exceptions en C : on renvoie un code d'erreur et le résultat par pointeur */
int diviser(int a, int b, int *resultat) {
    if (b == 0) {
        return -1;             /* échec */
    }
    *resultat = a / b;
    return 0;                  /* succès */
}

int main(void) {
    int r;
    if (diviser(10, 0, &r) != 0) {
        printf("Erreur : division par zéro\n");
    }
    FILE *f = fopen("absent.txt", "r");
    if (f == NULL) {           /* valeur spéciale + errno */
        perror("fopen");       /* fopen: No such file or directory */
        return 1;
    }
    fclose(f);
    return 0;
}''',
            "java": r'''public class Erreurs {
    static double diviser(int a, int b) {
        if (b == 0) {
            throw new IllegalArgumentException("division par zéro");   // lever
        }
        return (double) a / b;
    }

    public static void main(String[] args) {
        try {
            int n = Integer.parseInt("abc");        // NumberFormatException
            System.out.println(diviser(10, n));
        } catch (NumberFormatException e) {         // capturer (le cas le plus précis d'abord)
            System.out.println("Ce n'est pas un nombre");
        } catch (IllegalArgumentException e) {
            System.out.println("Erreur : " + e.getMessage());
        } finally {                                 // exécuté dans tous les cas
            System.out.println("fin");
        }
    }
}''',
            "c++": r'''#include <iostream>
#include <stdexcept>
#include <string>

double diviser(int a, int b) {
    if (b == 0) {
        throw std::invalid_argument("division par zéro");   // lever
    }
    return static_cast<double>(a) / b;
}

int main() {
    try {
        int n = std::stoi("abc");                // lève std::invalid_argument
        std::cout << diviser(10, n) << std::endl;
    } catch (const std::invalid_argument& e) {   // capturer
        std::cout << "Erreur : " << e.what() << std::endl;
    } catch (...) {                              // tout le reste
        std::cout << "Erreur inconnue" << std::endl;
    }
    std::cout << "fin" << std::endl;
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
