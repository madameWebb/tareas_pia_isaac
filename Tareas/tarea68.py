# Tarefa 68.

# Sonarate isto:

# Unha inmobiliaria dunha cidade manexa unha lista de inmobles como a seguinte:

# [{'ano': 2000, 'metros': 100, 'habitacións': 3, 'garaxe':  True, 'zona': 'A'},
# {'ano': 2012, 'metros': 60, 'habitacións': 2, 'garaxe':  True, 'zona': ' B'},
# {'ano': 1980, 'metros': 120, 'habitacións': 4, 'garaxe':  False, 'zona': 'A'},
# {'ano': 2005, 'metros': 75, 'habitacións': 3, 'garaxe':  True, 'zona': ' B'},
# {'ano': 2015, 'metros': 90, 'habitacións': 2, 'garaxe':  False, 'zona': 'A'}]

# Tratase de facer algo similar ao antiguo exercicio, pero neste caso usaranse Dataclass. Crea unha lista de obxectos que representen aos inmobles. Ten en conta que agora estás a fecer POO, polo que o prezo deberá ser unha propiedade calculada.

# Posto que hai dous tipos de inmobles, non sería mala idea ter unha clase diferente para cada tipo de inmoble (aínda que non é estritamente necesario).

# O prezos para as dúas clases de obxectos se calculan do seguinte xeito:

#     Zona A: prezo = (metros * 1000 + habitacións * 5000 + garaxe * 15000) * (1- antiguedad/100)
#     Zona  B: prezo = (metros * 1000 + habitacións * 5000 + garaxe * 15000) * (1- antiguedad/100) * 1.5

# Finalmente, deberás construír unha función que permita facer a procura de inmobles en función dun orzamento dado.

# A función recibirá como entrada a lista de inmobles e un prezo, e devolverá outra lista cos inmobles no que o prezo sexa menor ou igual que o dado.

# Lembra facer os test.

# Versión nova:

# En vez de ter unha lista de diccionarios, pasa a ter unha lista de obxectos (dataclass). O obxecto debe ter un método prezo que devolba a o prezo do inmoble.

## ¡¡NO CUMPLE EL ENUNCIADO!!

from dataclasses import dataclass, field
import time


@dataclass
class Inmoble:
    ano: int
    metros: float
    habitacions: int
    garaxe: bool
    antiguedade: int = field(init=False)
    def __post_init__(self):
        self.antiguedade = time.localtime().tm_year - self.ano

@dataclass
class Zona_a(Inmoble):
    # Zona A: prezo = (metros * 1000 + habitacións * 5000 + garaxe * 15000) * (1- antiguedad/100)
    prezo: float  = field(init=False)
    def __post_init__(self):
        super().__post_init__()
        self.prezo = (self.metros * 1000 + self.habitacions * 5000 + self.garaxe * 15000) * (1 - self.antiguedade/100)

@dataclass
class Zona_b(Zona_a):
    # Zona  B: prezo = (metros * 1000 + habitacións * 5000 + garaxe * 15000) * (1- antiguedad/100) * 1.5
    prezo: float = field(init=False)
    def __post_init__(self):
        super().__post_init__()
        self.prezo = self.prezo * 1.5

def buscar_inmuebles(inmobles:list[dict[str, int | str | bool | float]], busca_prezo: float) ->list[Zona_a | Zona_b]:
    lista: list[Zona_a | Zona_b] = []
    for elemento in inmobles:
        ano = int(elemento["ano"])
        metros = float(elemento["metros"])
        habitacions = int(elemento["habitacions"])
        garaxe = bool(elemento["garaxe"])
        zona = str(elemento["zona"]).strip()
        if zona == "A":
            inmoble: Zona_a = Zona_a(ano, metros, habitacions, garaxe)
            if inmoble.prezo <= busca_prezo:
                lista.append(inmoble)
        elif zona == "B":
            inmoble: Zona_b = Zona_b(ano, metros, habitacions, garaxe)
            if inmoble.prezo <= busca_prezo:
                lista.append(inmoble)
        else: 
            continue
    return lista

def mostrar(lista:list[Zona_a | Zona_b])-> None:
    for elemento in lista:
        print(elemento)



if __name__ == "__main__":

    lista_inmuebles = [
        {'ano': 2000, 'metros': 100, 'habitacions': 3, 'garaxe':  True, 'zona': 'A'},
        {'ano': 2012, 'metros': 60, 'habitacions': 2, 'garaxe':  True, 'zona': ' B'},
        {'ano': 1980, 'metros': 120, 'habitacions': 4, 'garaxe':  False, 'zona': 'A'},
        {'ano': 2005, 'metros': 75, 'habitacions': 3, 'garaxe':  True, 'zona': ' B'},
        {'ano': 2015, 'metros': 90, 'habitacions': 2, 'garaxe':  False, 'zona': 'A'}
        ]
    precio = 150000

    lista_buscada = buscar_inmuebles(lista_inmuebles, precio)
    mostrar(lista_buscada)
