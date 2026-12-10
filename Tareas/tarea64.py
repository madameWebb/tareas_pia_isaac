# Tarefa 64. Valores por defecto.

# Crea unha dataclass chamada Produto cos seguintes atributos:

#     nome: nome do produto.
#     prezo: prezo do produto.
#     stock: número de unidades dispoñibles, cun valor por defecto de 0.

# Crea tres produtos, dous deles indicando o stock e outro utilizando o valor por defecto.

# Mostra a información de todos os produtos.



from dataclasses import dataclass


@dataclass
class Producto:
    nome: str
    prezo: float 
    stock: int = 0 #Valores por defecto al final, si no peta.

if __name__ == "__main__":

    p_1: Producto = Producto("lavavajillas", 1.25 , 6)
    p_2: Producto = Producto("Papel de cocina", 0.99)
    p_3: Producto = Producto("Detergente", 9.99, 5)

    print(p_1)
    print(p_2)
    print(p_3)