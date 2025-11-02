n = float(input("Ingrese un número para verificar si es primo: "))
if n > 1:
    for i in range(2, int(n)):
        if (n % i) == 0:
            print(f"{n} no es un número primo.")
            break
    else:
        print(f"{n} es un número primo.")