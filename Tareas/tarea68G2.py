from dataclasses import dataclass, field
import time


@dataclass
class Inmoble:
    ano: int
    metros: float
    habitacions: int
    garaxe: bool
    antiguedade: int = field(init=False)

    def __post_init__(self) -> None:
        self.antiguedade = time.localtime().tm_year - self.ano

    def _prezo_base(self) -> float:
        return (
            self.metros * 1000
            + self.habitacions * 5000
            + self.garaxe * 15000
        ) * (1 - self.antiguedade / 100)

    def prezo(self) -> float:
        raise NotImplementedError("Debe implementarse en cada zona.")


@dataclass
class Zona_a(Inmoble):
    # Zona A: prezo = (metros * 1000 + habitacións * 5000 + garaxe * 15000) * (1 - antiguedade/100)
    def prezo(self) -> float:
        return self._prezo_base()


@dataclass
class Zona_b(Inmoble):
    # Zona B: prezo = (metros * 1000 + habitacións * 5000 + garaxe * 15000) * (1 - antiguedade/100) * 1.5
    def prezo(self) -> float:
        return self._prezo_base() * 1.5


def crear_inmobles(datos: list[dict[str, int | str | bool | float]]) -> list[Inmoble]:
    inmobles: list[Inmoble] = []
    for item in datos:
        habitacions = int(item.get("habitacions", item.get("habitacións", 0)))
        zona = str(item["zona"]).strip().upper()
        ano = int(item["ano"])
        metros = float(item["metros"])
        garaxe = bool(item["garaxe"])

        if zona == "A":
            inmobles.append(Zona_a(ano, metros, habitacions, garaxe))
        elif zona == "B":
            inmobles.append(Zona_b(ano, metros, habitacions, garaxe))
    return inmobles


def buscar_inmuebles(inmobles: list[Inmoble], busca_prezo: float) -> list[Inmoble]:
    return [inmoble for inmoble in inmobles if inmoble.prezo() <= busca_prezo]


def mostrar(lista: list[Inmoble]) -> None:
    for elemento in lista:
        print(f"{elemento} -> prezo: {elemento.prezo():.2f}")


if __name__ == "__main__":
    lista_inmuebles = [
        {"ano": 2000, "metros": 100, "habitacións": 3, "garaxe": True, "zona": "A"},
        {"ano": 2012, "metros": 60, "habitacións": 2, "garaxe": True, "zona": " B"},
        {"ano": 1980, "metros": 120, "habitacións": 4, "garaxe": False, "zona": "A"},
        {"ano": 2005, "metros": 75, "habitacións": 3, "garaxe": True, "zona": " B"},
        {"ano": 2015, "metros": 90, "habitacións": 2, "garaxe": False, "zona": "A"},
    ]
    objetos_inmobles = crear_inmobles(lista_inmuebles)
    filtrados = buscar_inmuebles(objetos_inmobles, 150000)
    mostrar(filtrados)