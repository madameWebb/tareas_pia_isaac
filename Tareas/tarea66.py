# Tarefa 66.

# Igual que na tarefa 66.

# Crea unha dataclass chamada Rectangulo cos atributos:

#     base: base do rectángulo.
#     altura: altura do rectángulo.

# Engade o atributo area e perimetro, tendo en conta que son atributos calculados.

# Comproba o seu funcionamento usando test.


from dataclasses import dataclass, field


@dataclass
class Rectangulo:
    base: float #base do rectángulo.
    altura: float #altura do rectángulo.
    area: float = field(init=False)

    def __post_init__(self):
        self.area = self.base * self.altura
        self.perimetro = self.base*2 + self.altura*2
    
