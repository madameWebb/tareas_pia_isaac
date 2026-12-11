from examen2 import vomitar_primos
def test_vomitar_primos():
    
    assert [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] == vomitar_primos(50)
    assert [2, 3, 5, 7, 11, 13, 17, 19, 23] == vomitar_primos(25)
    assert [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97] == vomitar_primos(100)