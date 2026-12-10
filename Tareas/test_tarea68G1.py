from tarea68G1 import Inmoble, Zona_a, Zona_b, crear_inmobles, buscar_inmuebles

def test_prezo_zona_a_e_zona_b():
    a = Zona_a(2000, 100, 3, True)
    b = Zona_b(2000, 100, 3, True)
    assert b.prezo() == a.prezo() * 1.5


def test_buscar_inmuebles_por_orzamento():
    datos = [
        {"ano": 2000, "metros": 100, "habitacións": 3, "garaxe": True, "zona": "A"},
        {"ano": 2012, "metros": 60, "habitacións": 2, "garaxe": True, "zona": " B"},
    ]
    inmobles = crear_inmobles(datos)
    resultado = buscar_inmuebles(inmobles, 150000)
    assert all(obj.prezo() <= 150000 for obj in resultado)