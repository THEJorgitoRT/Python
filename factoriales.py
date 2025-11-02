n = 10
factorial = 1

for i in range(1, n + 1):
    factorial = factorial * i
    print(' x '.join(str(x) for x in range(i, 0, -1)), f"= {factorial}")
