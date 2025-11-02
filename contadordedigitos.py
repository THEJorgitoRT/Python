n = int(input("Ingrese un número entero: "))
contador = 0
for digito in str(abs(n)):
    contador += 1
print("La cantidad de dígitos es:", contador)