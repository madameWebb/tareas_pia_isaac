# A Criba de Eratóstenes é un algoritmo clásico que permite atopar todos os
# números primos menores ou iguais a un número n dunha maneira bastante
# eficiente.
# A idea é sinxela:
# 1. Creamos unha lista con todos os números desde o 0 ata o n.
# 2. Consideramos inicialmente que todos son primos. Seguramente necesitarás
# unha lista de valores booleanos. . . ou non.
# 3. Comezando polo 2, eliminamos todos os seus múltiplos.
# • Para iso, comenzando en n * n (2*2) se marca como non primos todos
# os que vaian saindo sumándolle n (2)
# 4. Repetimos o proceso cos seguintes números que sigan sendo primos.
# 1
# 5. Os números que queden sen eliminar serán primos.
# Obxectivo:
# Fai unha función que reciba coma parámetro un número enteiro e nos devolva
# unha lista cos números primos menores ou iguais a ese número usando a Criba
# de Eratóstenes.
# Valorarase o uso de list comprehension, slices, etc na medida do posible


def vomitar_primos(n: int) -> list [int]:
    # 0, 1 no son primos, 2 es el primer primo
    primos: list[bool] = list(True for t in range(n+1))
    vomitados: list[int] = []

    def comprobar(lista: list[bool], num: int) -> list [bool]:
        for i in range(len(primos)):
            if primos[i] == True:
                if i / num == 1:
                    continue
                elif i % num == 0:
                    primos[i] = False
        return lista
    
    for i in range(len(primos)):
        if i == 0 or i == 1:
            primos[i] = False
        else:
            primos = comprobar(primos, i)

    
    for i in range(len(primos)):
        if primos[i] == True:
            vomitados.append(i)
    
    return vomitados
            

if __name__ == "__main__":
    print (vomitar_primos(100))
    print (vomitar_primos(50))
    print (vomitar_primos(25))
    