# Tarefa60. Numpy
import numpy as np

#     Crea un array de 1D cos números do 0 ao 9
num_09: np.ndarray = np.arange(10, dtype=np.int64)
print(num_09)
print(num_09.strides)

#     Crea un array de 1D cos números do 1 ao 10
num_110: np.ndarray = np.arange(1, 11, dtype=np.int64)
print(num_110)

#     Indica dos elementos do seguinte array cales son pares:
arr1 = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
pares = arr1[arr1 % 2 == 0]
pares2 = arr1[0:len(arr1):2]
print(pares)
print(pares2)


#     Do seguinte array, substitúe todos os números impares por 0
arr2 = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
pares_0 = arr2.copy()
pares_0[pares_0 % 2 != 0] = 0
# np.where es una función de NumPy que evalúa una condición lógica sobre un array y devuelve un array nuevo eligiendo valores según sea True o False (o bien devuelve los índices donde se cumple la condición).
#Con 3 argumentos: np.where(condicion, valor_si_true, valor_si_false)
pares_02 = np.where(arr2 % 2 != 0, 0, arr2)
print(pares_0)
print(pares_02)

#     Une os arrays a e b de xeito que as filas de b se encontren debaixo das de a.

a = np.arange(10).reshape(2,-1)
b = np.repeat(1, 10).reshape(2,-1)
print("a", a)
c = np.append(a, b).reshape(4,-1)
print("c", c)
print("c", c.shape)

# otras opciones
# Opción 1: vstack (vertical stack -> apila filas de b debajo de a)
c_vstack = np.vstack((a, b))
print(c_vstack.shape)

# Opción 2: concatenate con axis=0 (une a lo largo del eje de filas)
c_concat = np.concatenate((a, b), axis=0)
print(c_concat.shape)

#     Une os arrays a e b de xeito que as columnas de b se encontren a dereita das de a.
d = np.concatenate((a, b), axis=1)
print(d)

# otra forma
d_1 = np.hstack((a, b))
print(d_1)



