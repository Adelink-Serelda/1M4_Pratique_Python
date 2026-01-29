camelot = ['Arthur', 'Merlin', 'Lancelot', 'Robin', 'Perceval', 'Karadoc']
#Je créé une liste

print (len(camelot)) #longueur ici me donne le nb d'éléments dans ma liste
print (camelot[1]) #Pour imprimer l'élément 1 (commence à 0)

camelot[1] = ("Tim") #On assigne un nouvel élément à 1

print(camelot)

print ("Merlin" in camelot) #Vérifie si l'élément est présent, répond par booléen

print(camelot[-1]) #indice négatif pour parcourir de la fin, -1 est dont le dernier élément

quizz = ["meaning", 42] #assignation d'une liste

question, reponse = ["meaning", 42] #assignation des éléments de la liste à des variables

print(question)
print(reponse)
print (quizz)

training = ["initiation", 5, 12, 2500]
trainings = [["initiation", 5, 12, 2500],
             ["django, 4, 12, 2000"],
             ["Java", 4, 12, 2300]] #on peut mettre à la ligne ce type de tableau pour la lisibilité, c'est au choix


