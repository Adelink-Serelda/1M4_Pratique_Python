from pack import module_19

t_python = ("python, initiation", 5, ["Luke","Leia", "Han"], 3, 2300)

try:
    module_19.add_student("john doe", t_python)
except ValueError:
    print("Désolée, formation complète")
except (LookupError, IndexError):
    print("Autre traitement")

print(t_python)
#Ajout d'une exception dans le module (raise) et le programme s'arrête