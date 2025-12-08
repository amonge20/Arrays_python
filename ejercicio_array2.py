import numpy as np

# 9. Crea un arrays lleno de 1s con una longitud dada por el usuario
Nueva_Longitud = int(input("Introduce un numero para mostrar la longitud:"))
Array_Longitud = np.full(Nueva_Longitud, 1)
print("Longitud del array: ",Array_Longitud)
print("")

# 10.Cambia la forma del array para que tenga una estructura de tipo (filas, columnas)
filas = int(input("Introduce el numero de filas: "))
columnas = int(input("Introduce el numero de filas: "))

# Si el numero de filas y columnas coinciden con el numero de 1s pedidos, se puede hacer una matriz
# Por el caso contrario saltara un error
if filas * columnas != Nueva_Longitud:
    print("No se puede cambiar la forma")
    exit()
else:
    array_reshaped = Array_Longitud.reshape(filas,columnas)
    print("Longitud del array con reshape")
    print(array_reshaped)
    print("")
    
# 11.Crea una “matriz identidad” con la misma forma que el array anterior (filas, columnas)
matriz_identidad = np.eye(filas, columnas)
print(matriz_identidad)
print("")

# 12.Concatena ambas estructuras horizontalmente y verticalmente
#  (Pista: Investiga el funcionamiento de concatenate() y de vstack() y hstack() de numpy)
horinzontal = np.hstack((array_reshaped, matriz_identidad))
vertical = np.vstack((array_reshaped, matriz_identidad))

# Resultado
print("Concatenación horinzontal:")
print(horinzontal)
print("")

print("Concatenación vertical:")
print(vertical)