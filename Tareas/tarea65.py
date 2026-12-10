# Tarefa 65.

# Crea unha dataclass chamada Rectangulo cos atributos:

#     base: base do rectángulo.
#     altura: altura do rectángulo.

# Engade dous métodos:

#     calcular_area(): devolve a área do rectángulo.
#     calcular_perimetro(): devolve o perímetro.

# Comproba o seu funcionamento usando test.


from dataclasses import dataclass


@dataclass
class Rectangulo:
    base: float #base do rectángulo.
    altura: float #altura do rectángulo.

    def calcular_area(self) -> float:  #devolve a área do rectángulo.
        return self.base*self.altura
    def calcular_perimetro(self) -> float: #devolve o perímetro.
        return self.base*2 + self.altura*2

