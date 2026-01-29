import os
os.listdir(r"C:\Users\adeli\Desktop\Formation DEV\MODULE 1 competences du metier\4-Initiation au langage Python\codes_apprentissage\support_cours")

os.scandir(r"C:\Users\adeli\Desktop\Formation DEV\MODULE 1 competences du metier\4-Initiation au langage Python\codes_apprentissage\support_cours")

for item in os.scandir(r"C:\Users\adeli\Desktop\Formation DEV\MODULE 1 competences du metier\4-Initiation au langage Python\codes_apprentissage\support_cours"):
    print(item) #retourne les objets de type "direntry"
