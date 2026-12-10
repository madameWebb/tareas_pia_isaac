from tarea68G2 import Zona_a, Zona_b, crear_inmobles, buscar_inmuebles


def test_crear_inmobles_limpia_zona_e_habitacions():
    datos = [
        {"ano": 2012, "metros": 60, "habitacións": 2, "garaxe": True, "zona": " B"},
    ]
    resultado = crear_inmobles(datos)
    assert len(resultado) == 1
    assert isinstance(resultado[0], Zona_b)
    assert resultado[0].habitacions == 2


def test_prezo_zona_b_es_1_5_veces_zona_a():
    a = Zona_a(2000, 100, 3, True)
    b = Zona_b(2000, 100, 3, True)
    assert b.prezo() == a.prezo() * 1.5


def test_buscar_inmuebles_filtra_por_orzamento():
    datos = [
        {"ano": 2000, "metros": 100, "habitacións": 3, "garaxe": True, "zona": "A"},
        {"ano": 1980, "metros": 120, "habitacións": 4, "garaxe": False, "zona": "A"},
        {"ano": 2015, "metros": 90, "habitacións": 2, "garaxe": False, "zona": "A"},
    ]
    inmobles = crear_inmobles(datos)
    presupuesto = 120000
    encontrados = buscar_inmuebles(inmobles, presupuesto)
    assert all(inmoble.prezo() <= presupuesto for inmoble in encontrados)