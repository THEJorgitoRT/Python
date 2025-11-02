for i in range(1, 11):
    print(f"Tabla del {i}:")
    for j in range(1, 11):
        multiplicacion = i * j
        
        if multiplicacion % 2 == 0:
            print(f"{i} x {j} = {multiplicacion} = Es par")
        else:
            print(f"{i} x {j} = {multiplicacion} = Es impar")
    print()
