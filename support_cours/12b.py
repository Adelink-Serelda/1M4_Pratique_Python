training = [("Python",["Adelin"])]

students = ["Adelin"]

if len(students) > 0:
    print("On assure la formation")

print(len(students) > 0) #Renvoi un booléen
#On peut tester aussi en retirant ">0" et la fonction renvoie le nb d'inscrits
#On peut tester directement student et renvoi la liste, avec noms, ou vide.

def assurer_formation(students:list):
    return bool(students) #convertir en booléen ce qui est renvoyé

print(assurer_formation(students))

if training and training[0][1]:
    print("OK")
else:
    print("Pas de formation")

def annuler_formation(students:list):
    return not students

print(annuler_formation(students))
