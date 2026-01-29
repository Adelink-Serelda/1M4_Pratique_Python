def ma_func():
    return 42


value = ma_func()

print(value)

value = ma_func

print(value) #On remarque que c'et la fonction qui a été attribuée et non la valeur en retour
print(value()) #Utiliser la fonction à travers la variable

#On peut donc ranger les fonctions, dans variables, listes ...