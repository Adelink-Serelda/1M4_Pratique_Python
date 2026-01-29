camelot = {"king":"Arthur"} #On créé un dictionnaire {clé:valeur}

print (len(camelot))
print (camelot) #affiche le dictionnaire

print(camelot["king"]) #valeur de la clé king = arthur

camelot["king"] = "Pendragon" #On change la valeur de la clé king

print(camelot)

camelot["wizard"] = "Merlin" #On ajoute un couple clé/valeur au dictionnaire

print(camelot)

print(camelot.keys()) #Affiche les clés (itérations)
print(camelot.values()) #affiche les valeurs
print(camelot.items()) #Affiche les couples

for roles in camelot.keys():
    print(roles) #Affiche les clés