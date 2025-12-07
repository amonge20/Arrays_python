import numpy as np
# ARRAYS 1D PARTE 1
# 1. Crea un array_1 lleno ceros con una longitud de 8 elementos
array_1 = np.arange(8)
array_1[:] = 0
print("Array lleno de ceros:",array_1)
print("")

# 2. Haz que todos los elementos de este array sean igual a 2
array_1[array_1 == 0] = 2
print("Array lleno de 2:",array_1)
print("")

# 3. Crea un array_2 que contenga todos los números pares del 1 al 10.
array_2 = np.arange(1,11)
numeros_pares = array_2[array_2 % 2 == 0]
print("Recorriendo array de 1 a 10 pares:",numeros_pares)
print("")

# 4. Suma todos los elementos del array_2 usando un bucle y después usando un método
# de numpy. Compara los resultados
suma = 0
for i in range(len(array_2)):
    suma += array_2[i]

SumArray = np.sum(array_2)

print("Suma de elementos en una lista:",suma)
print("Suma de elementos en un array NP:",SumArray)

print("")
# 5. Revierte array_2 y guárdalo en una variable independiente.
array_2_Revertido = array_2[::-1]
print("Array inversa:",array_2_Revertido)

print("")
# 6. Encuentra los elementos comunes entre array_1 y array_2 y entre array_2 y
# array_2_revertido 
comunes1 = list(set(array_1) & set(array_2))
comunes2 = list(set(array_2) & set(array_2_Revertido))

print("Numeros comunes en array_1 y array_2:",comunes1)
print("Numeros comunes en array_2 y array_2_revertido:",comunes2)

print("")
# 7. Crea un arrays lleno de 1s con una longitud dada por el usuario
Nueva_Longitud = int(input("Introduce un numero para mostrar la longitud:"))
Array_Longitud = ["1s"]  * Nueva_Longitud
print(Array_Longitud)

# ARRAYS 1D PARTE 2
# 1. Crea un array con 15 números enteros aleatorios entre 1 y 100

# 2. Multiplica todos los elementos del array usando un bucle y después usando un
# método de numpy. Compara los resultados

# 3. Crea otro array con 15 números decimales aleatorios entre 0 y 1

# 4. Suma los elementos de ambos arrays elementos por elemento. Resuélvelo usando un
# operador y después con una función de numpy
#  (Pista: busca en google que función de numpy hace esto)

# 5. Ahora réstalos. Resuélvelo usando un operador y después con una función de numpy
# (Pista: busca en google que función de numpy hace esto)
