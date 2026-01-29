src_file = r"C:\Users\adeli\Desktop\Formation DEV\MODULE 1 competences du metier\4-Initiation au langage Python\codes_apprentissage\support_cours\demo_hello.py"
#il faut mettre un "r" devant le chemin car le langage windows est différent de python.

my_file = open(src_file, "rt") #fichier ouvert assigné en variable

print(my_file.read()) #lit jusqu'à la fin
print(my_file.seek(0)) #pour retourner au début du fichier
print(my_file.read(2)) #pour lire "jusqu'à"
print(my_file.read(2)) #on remarque que la lecture suit son cours et ne revient pas au début
print(my_file.readline()) #lit la ligne jusqu'à la fin (retour à la ligne)
print(my_file.seek(0))
print(my_file.readlines())
print(my_file.seek(0))

for line in my_file:
    print(len(line))

my_file.close() #fermer le fichier.

with open(src_file) as my_file: #créer un bloc qui ferme automatiquement le fichier à la fin, le as sert à assigner à la variable.
    for line in my_file:
        print(line)

dest_file = open("dest.txt","wt") #créé un fichier à la source de celui appelé précédemment
dest_file.write("chaine") #on utilise write pour écrire, et ça renvoie le nombre de caractères écris
