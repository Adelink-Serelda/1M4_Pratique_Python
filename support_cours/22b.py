from pathlib import Path

print(Path("toto/titi"))
print(__file__)
print(Path().resolve()) #sans resolve, renvoie un "." = répertoire local, resolve donne le chemin
print(Path().resolve().parent)
print(Path().resolve().parent / "toto")