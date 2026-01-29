camelot = ['Arthur', 'Merlin', 'Lancelot', 'Robin', 'Perceval', 'Karadoc']

#del camelot #Variable supprimée
#print(camelot)#

camelot = ['Arthur', 'Merlin', 'Lancelot', 'Robin', 'Perceval', 'Karadoc']
del camelot[1]#supprimer entité 1
print(camelot)

print ("Arthur" in camelot) #Renvoi le booléen true
print("Merlin" in camelot) #Renvoi le booléen false
print("Merlin" not in camelot) #Renvoi le booléen true

camelot.append('Morgane') #.append ajoute à la liste
print(camelot)

print (camelot.pop()) #.pop retourne et supprime le dernier élément de la liste (sans paramètres)
print(camelot)

print(camelot.pop(0)) #emplacement dans .pop pour choisir emplacement de l'élément à supprimer
print(camelot)

print(camelot.insert(1,"Perceval")) #insert un élément à l'emplacement donné mais ne renvoi rien
print(camelot)

camelot = ['Arthur', 'Merlin', 'Lancelot', 'Robin', 'Perceval', 'Karadoc']

camelot.sort() #tri par type et ordre (ici tout du même type donc ordre alphabêtique)
print(camelot)

print(sorted(camelot)) #Affiche les éléments triés sans les changer dans la variable

camelot = ['Arthur', 'Merlin', 'Lancelot', 'Robin', 'Perceval', 'Karadoc']

heroes_for_quest = camelot

print(camelot)
print(heroes_for_quest)

quest_graal = heroes_for_quest.pop(2) #extraction du 2ème héros
print(quest_graal) #Lancelot est le héros de la quête graal
print(heroes_for_quest) #Lancelot n'est plus dans la liste des héros
print(camelot) #Lancelot n'est plus dans la liste camelot

#Assigner la variable va modifier également la variable de départ

print(id(camelot)) #Vérifie l'identité de la variable
print(id(heroes_for_quest))
print(id(camelot), id(heroes_for_quest))
print(id(camelot) == id(heroes_for_quest)) #Renvoi booléen si les identités sont identiques ou non

print(camelot is heroes_for_quest) #Autre méthode pour vérifier si les identités sont identiques, renvoi booléen

camelot = ['Arthur', 'Merlin', 'Lancelot', 'Robin', 'Perceval', 'Karadoc']

heroes_for_quest = list(camelot) #Première méthode pour éviter les doublons
print(heroes_for_quest)
print(camelot is heroes_for_quest) #On a bien un false

heroes_for_quest = camelot[:] #Autre méthode
print(camelot is heroes_for_quest)

heroes_for_quest = camelot.copy() #Méthode la plus propre mais copy en surface
print(camelot is heroes_for_quest)

