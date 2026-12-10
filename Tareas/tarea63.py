# Tarefa 63. Dataclass básico.

# Crea unha dataclass chamada Persoa que teña os seguintes atributos:

#     nome: cadea de texto.
#     idade: número enteiro.
#     cidade: cadea de texto.

# Crea dous obxectos desta clase e mostra os seus datos por pantalla.

# Fai probas creando obxectos cos mesmos valores para comprobar que o operador == funciona ben.



from dataclasses import dataclass, asdict


@dataclass
class Persona:
    nome: str
    cidade: str
    idade: int = 1 #Valores por defecto al final, si no peta.

    def __repr__(self) -> str:
        return f"{self.nome}, {self.idade}, {self.cidade}"
if __name__ == "__main__":

    persona_1: Persona = Persona("Irene", "Vigo", 16)
    persona_2: Persona = Persona("Irene", "Vigo", 16)

    print(persona_1)
    print(persona_1 == persona_2)
    print(asdict(persona_1))