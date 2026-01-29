camelot = ["Arthur", "Merlin", "Lancelot", "Robin", "Perceval", "Karadoc"]
wizards = ["Merlin", "Tim"]

for knight in camelot:
    print(knight.upper())

for index, knight in enumerate(camelot):
    if index % 2:
        print (knight.lower())
    else:
        print(knight.upper())
