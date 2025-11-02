numero = int(input("Ingrese un número entero positivo: "))
invertido = 0
longitud = len(str(numero))  # contamos cuántos dígitos tiene

for i in range(longitud):
    digito = numero % 10
    invertido = invertido * 10 + digito
    numero //= 10

print("El número invertido es:", invertido)
