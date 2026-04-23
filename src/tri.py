def tri_bulles(liste):
    """Trie une liste avec l'algorithme de tri à bulles"""
    n = len(liste)
    liste = liste.copy()
    for i in range(n):
        for j in range(0, n - i - 1):
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
    return liste

def tri_inverse(liste):
    """Trie une liste dans l'ordre décroissant"""
    return tri_bulles(liste)[::-1]