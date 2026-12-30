
h = int(input("H : "))

for L in range(1, h + 1):
    espaces = h - L
    etoiles = L * 2 - 1
    print(" " * espaces + "*" * etoiles)
