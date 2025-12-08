import numpy as np
import random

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

# Bucle de suma con lista
suma = 0
for i in range(len(array_2)):
    suma += array_2[i]

# Suma con metodo de numpy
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
print("")

# ARRAYS 1D PARTE 2
# 1. Crea un array con 15 números enteros aleatorios entre 1 y 100
array_aleatorio = np.random.randint(1,101,15)
print("Array aleatorio del 1 al 100:",array_aleatorio)
print("")

# 2. Multiplica todos los elementos del array usando un bucle y después usando un
# método de numpy. Compara los resultados
# Bucle de multiplicacion con lista
multiplicacion = 1

for i in range(len(array_2)):
    multiplicacion *= array_2[i]

# Multiplicacion con metodo de numpy
MultArray = np.prod(array_2)
print("Multiplicacion de elementos en una lista:",multiplicacion)
print("Multiplicacion de elementos en un array NP:",MultArray)
print("")

# 3. Crea otro array con 15 números decimales aleatorios entre 0 y 1
array_decimal = [random.random() for _ in range(15)]
print("Array decimal aleatorio entre 0 y 1:",array_decimal)
print("")

# 4. Suma los elementos de ambos arrays elementos por elemento. Resuélvelo usando un
# operador y después con una función de numpy
#  (Pista: busca en google que función de numpy hace esto)
listaOperador1 = np.array([1,2,3,4,5])
listaOperador2 = np.array([10,20,30,40,50])

# Suma de las listas
suma_array = listaOperador1 + listaOperador2
suma_array_np = np.add(listaOperador1, listaOperador2)

# Resultados
print("Suma de los 2 arrays",suma_array)
print("Suma de los 2 arrays con numpy:",suma_array_np)
print("")

# 5. Ahora réstalos. Resuélvelo usando un operador y después con una función de numpy
# (Pista: busca en google que función de numpy hace esto)
resta_array = listaOperador1 - listaOperador2
resta_array_np = np.subtract(listaOperador1, listaOperador2)

# Resultados
print("Resta de los 2 arrays:",resta_array)
print("Resta de los 2 arrays con numpy:",resta_array_np)   
print("")

# 6. Haz lo mismo con la multiplicación elemento por elemento. Usa un operador y
# después con una función de numpy
#  (Pista: busca en google que función de numpy hace esto)
multiplicacion_array = listaOperador1 * listaOperador2
multiplicacion_array_np = np.multiply(listaOperador1, listaOperador2)

# Resultados
print("Multiplicacion de los 2 arrays:",multiplicacion_array)
print("Multiplicacion de los 2 arrays con numpy:",multiplicacion_array_np)
print("")

# 7. Encuentra el valor más alto del primer array que has creado.
listaValores = np.array([5,10,15,20,25,30,35,40,45,50])
valor_mas_alto = np.max(listaValores)
print("El valor más alto del array es:",valor_mas_alto)
print("")

# 8. Calcula la media (mean), la mediana (median) y al deviación estandar (standard
# deviation) de los arrays (Nota: No nos importa el significado matemático de estos
# valores, lo importante es que encuentres que función de numpy necesitas. Puedes
# hacer la búsqueda en castellano o en inglés, aunque en inglés muchas veces suele
# haber más resultados).
mediArray1 = np.mean(listaValores)
mediArray2 = np.median(listaValores)
mediArray3 = np.std(listaValores)

print("Calculamos la media:",mediArray1)
print("Calculamos la mediana:",mediArray2)
print("Calculamos la media de la Deviación estandar:",mediArray3)