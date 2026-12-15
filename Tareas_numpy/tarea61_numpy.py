# Tarefa 61.
import numpy as np
#     Obten os elementos que se encontran en a e en b na mesma posicion.

a = np.array([1,2,3,2,3,4,3,4,5,6])
b = np.array([7,2,10,2,7,4,9,4,9,8])
c = np.column_stack((a, b))


#     Obten todos os numeros do array a que se encontren entre 5 e 10
d = np.array([2, 6, 1, 9, 10, 3, 27])
#indexación booleana
e = d[(d > 5) &  (d < 10)]
print(e)


#     Sexa a función maxx definida como:

def maxx(x, y):
    """Get the maximum of two items"""
    if x >= y:
        return x
    else:
        return y

# Fai que se aplique de xeito vectorial de tal xeito que se o aplicamos aos array f e g obteñamos o seguinte resultado.

f = np.array([5, 7, 9, 8, 6, 4, 5])
g = np.array([6, 3, 4, 8, 9, 7, 1])

# Dos alternativas
#Esta es la buena, creoq ue Isaac quería que usásemos np. vectorize
maxx_vec = np.vectorize(maxx)
h = maxx_vec(f, g)
print(h)  # [6 7 9 8 9 7 5]

# Equivalente exacto a x if x >= y else y
h_nat = np.maximum(f, g)
# o bien:
h_where = np.where(f >= g, f, g)

# pair_max(f, g)
# #> array([ 6.,  7.,  9.,  8.,  9.,  7.,  5.])



