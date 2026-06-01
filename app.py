# liste des nombres
nombres = [1, 4, 7, 10, 15, 18, 21, 24, 19, 15, 28, 89, 90]

# créer des listes vides
pairs = []
impairs = []

# parcourir chaque nombre
for nombre in nombres:

    # vérifier si le nombre est pair
    if nombre % 2 == 0:
        pairs.append(nombre)
    else:
        impairs.append(nombre)

# afficher les résultats
print("Pairs:", pairs)
print("Impairs:", impairs)