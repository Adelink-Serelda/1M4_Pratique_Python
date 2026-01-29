camelot = ["Arthur", "Merlin", "Lancelot", "Robin", "Perceval", "Karadoc"]

[knight.upper() for knight in camelot] #Transformation de tous les chevaliers en maj

[len(knight) for knight in camelot] #Liste des tailles de chaine de chaque donnée

training = ('initiation Python', 5, 12, 2500)

trainings = [("initiation Python", 5, ["john"], 12, 2500),
            ("Django", 4, [], 12, 2000),
            ("Javascript", 4, ["Luke", "Leia", "Han"], 12, 2300)]

def cancel_training(training):
    return not bool(training[2]) #Retourne l'inverse du booléen de l'emplacement 2, donc si il ya un inscrit ou non

print ([cancel_training(training) for training in trainings]) #va renvoyer si on annule ou non la formation.

print( [training
        for training in trainings
        if not cancel_training(training)]) #Affiche uniquement les formations qui sont assurées
#On peut écrire sur plusieurs lignes pour le confort visuel
