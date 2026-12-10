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
        raise NotImplementedError("Debe implementarse en cada subclase.")


@dataclass
class Zona_a(Inmoble):
    def prezo(self) -> float:
        return self._prezo_base()


@dataclass
class Zona_b(Inmoble):
    def prezo(self) -> float:
        return self._prezo_base() * 1.5


def crear_inmobles(datos: list[dict[str, int | str | bool | float]]) -> list[Inmoble]:
    inmobles: list[Inmoble] = []
    for item in datos:
        habitacions = item.get("habitacions", item.get("habitacións", 0))
        zona = str(item["zona"]).strip().upper()
        ano = int(item["ano"])
        metros = float(item["metros"])
        garaxe = bool(item["garaxe"])

        if zona == "A":
            inmobles.append(Zona_a(ano, metros, int(habitacions), garaxe))
        elif zona == "B":
            inmobles.append(Zona_b(ano, metros, int(habitacions), garaxe))
    return inmobles


def buscar_inmuebles(inmobles: list[Inmoble], busca_prezo: float) -> list[Inmoble]:
    return [inmoble for inmoble in inmobles if inmoble.prezo() <= busca_prezo]