# Tarefa 63. Dataclass básico.

# Crea unha dataclass chamada Persoa que teña os seguintes atributos:

#     nome: cadea de texto.
#     idade: número enteiro.
#     cidade: cadea de texto.

# Crea dous obxectos desta clase e mostra os seus datos por pantalla.

# Fai probas creando obxectos cos mesmos valores para comprobar que o operador == funciona ben.

from dataclasses import dataclass

@dataclass
class Persona():
    nome : str
    idade : int = 1
    cidade : str

def repr(self):
    return f"{self.nome} {self.idade} ({self.cidade})"