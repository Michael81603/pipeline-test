from src.tri import tri_bulles, tri_inverse

# ✅ Tests normaux
def test_tri_liste_normale():
    assert tri_bulles([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

def test_tri_liste_vide():
    assert tri_bulles([]) == []

def test_tri_un_element():
    assert tri_bulles([42]) == [42]

def test_tri_deja_trie():
    assert tri_bulles([1, 2, 3]) == [1, 2, 3]

def test_tri_inverse():
    assert tri_inverse([3, 1, 2]) == [3, 2, 1]

# ❌ Test qui va ECHOUER exprès (pour la démo)
def test_echec_demo():
    assert tri_bulles([5, 3, 1]) == [1, 3, 5]  # ✅ correct
    # Décommente la ligne suivante pour montrer un échec :
    # assert tri_bulles([5, 3, 1]) == [5, 3, 1]  # ❌ faux exprès