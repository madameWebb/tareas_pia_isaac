from tarea65 import Rectangulo

def test_calcular_area():
    r = Rectangulo(3, 4)
    assert r.calcular_area() == 12

def test_calcular_perimetro():
    r = Rectangulo(3, 4)
    assert r.calcular_perimetro() == 14