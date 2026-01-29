# say_hello(): #déclarer une fonction
    #print("hello world")
    #print("greetings")

def say_hello_to(who):
    print("Hello", who)

def give_greeting(): #declarer une fonction qui retourne une valeur
    value = "greeting"
    return value, 2, 3 #mot clé à utiliser pour retourner une valeur, avec virgule = tuple

print(give_greeting())

#(say_hello()) #retourne le txt et "none" car la fonction ne retourne aucune valeur

print(say_hello_to("Arthur")) #Paramètre de la fonction

def say_hello(who="world"):
    print("hello", who)

say_hello()
say_hello("Arthur")

def create_account(nid, value=100, overdraft=False): #si un paramètre est facultatif alors, tous ceux à droite doivent l'être
    print(nid, value, overdraft)

create_account("my Id", 100000, True)
create_account("My ID") #les paramètre value et overdraft sont par défaut
create_account("My ID", overdraft=True) #obligé de redéfinir overdraft si on veut laisser value par défaut

