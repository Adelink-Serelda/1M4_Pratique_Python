camelot = ["Arthur", "Merlin", "Lancelot", "Robin", "Perceval", "Karadoc"]
wizards = ["Merlin", "Tim"]

def upperise_kingdom(kingdom):
    for element in kingdom:
        yield element.upper()

#la fonction devient un générateur

print (upperise_kingdom(camelot))

gen = upperise_kingdom(camelot)

for item in gen:
    print(item)

print("----")

for item in gen: #le générateur est épuisé, utilisable une fois
    print(item)

print("----")

for item in upperise_kingdom(camelot):
    print(item)

print((knight.upper() for knight in camelot)) #On obtient un générateur (autre syntaxe)