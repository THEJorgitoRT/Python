caracter_estrella = "*"
altura = 6

for fila in range(altura, 0, -1):
    num_asteriscos = 2 * fila - 1
    num_espacios = altura - fila
    linea = " " * num_espacios + caracter_estrella * num_asteriscos
    print(linea)