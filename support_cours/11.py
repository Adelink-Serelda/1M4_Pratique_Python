#Clic Ctrl+Q deux fois pour avoir les info sur la fonction.
def add_hero_to_quest(hero: str, quest_party: list): #types hints informent des valeures attendues
    """
    Ajoute un héro à une quète.

    lorem ipsum
    :param hero: Nom du héro
    :param quest_party: Liste  de héros, limité à 10
    :return:
    """
    quest_party.append(hero)

quest_graal = [] #en précisant le type, pycharm va proposer les bonnes fonctionnalités
quest_lost_arch = []

add_hero_to_quest("Perceval", quest_graal)
add_hero_to_quest("Indiana Jones", quest_lost_arch)