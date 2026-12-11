from examen1 import maximo_comun_divisor
def test_maximo_comun_divisor():
    lista: list[list[int]] = [[12,48,36],[5,20,15],[1,100,33],[None, 100, -33]]
    for elemento in lista:
        assert elemento[0] == maximo_comun_divisor(elemento[1],elemento[2])