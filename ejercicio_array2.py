import numpy as np

# 9. Crea un arrays lleno de 1s con una longitud dada por el usuario
Nueva_Longitud = int(input("Introduce un numero para mostrar la longitud:"))
Array_Longitud = np.full(Nueva_Longitud, "1s", dtype=str)
print(Array_Longitud)
print("")

# 10.Cambia la forma del array para que tenga una estructura de tipo (filas, columnas)


# 11.Crea una “matriz identidad” con la misma forma que el array anterior (filas, columnas)
matriz_identidad = np.identity(3)
print(matriz_identidad)

# 12.Concatena ambas estructuras horizontalmente y verticalmente
#  (Pista: Investiga el funcionamiento de concatenate() y de vstack() y hstack() de numpy)
