from pack import module_19

#training= ('initiation Python', 5, 12, 2500)

trainings = [("initiation Python", 5, ["john"], 12, 2500),
            ("Django", 4, [], 12, 2000),
            ("Javascript", 4, ["Luke", "Leia", "Han"], 12, 2300)]

module_19.add_student("john doe", trainings[1])

print(trainings)
