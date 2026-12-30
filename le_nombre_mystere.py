
nombre_secret = 37
essais = 0
nombre = 0

while nombre != nombre_secret:
    nombre = int(input("Ton nombre : "))
    essais = essais + 1

    if nombre < nombre_secret:
        print("Trop petit")

    elif nombre > nombre_secret:
        print("Trop grand")

print(f"Bravo, trouvé en {essais} essais")