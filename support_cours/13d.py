camelot = ["Arthur", "Merlin", "Lancelot", "Robin", "Perceval", "Karadoc"]
wizards = ["Merlin", "Tim"]

for knights in camelot:
    print(knights)
    if knights in wizards:
        print("Ok you have a wizard")
        break #continue pour continuer à féliciter les chevalier et ignorer le sorcier
    print("Hourra")
