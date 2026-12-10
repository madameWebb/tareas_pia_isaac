# Tarefa 67

# Crea unha dataclass chamada Persoa cos seguintes atributos:

#     nome: nome da persoa.
#     idade: idade da persoa

# Se a idade é negativa, debes lanzar unha excepción ValueError cunha mensaxe explicativa

from dataclasses import dataclass


@dataclass
class Persoa:
    nome: str
    idade: int
    
    def __post_init__(self):
        if self.idade < 0:
            raise ValueError("A idade non pode ser negativa.")

if __name__ == "__main__":
    
    try:
        p: Persoa = Persoa("Irene", -2)
        print(p)
    except ValueError as e:
        print(f"Erro: {e}")