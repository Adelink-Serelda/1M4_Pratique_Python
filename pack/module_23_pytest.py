def add_student(student, training:list):
    if len(training[2]) >= training[3]:
        raise ValueError("Training full")
    training[2].append(student)


def cancel_training(training):
    return not bool(training[2])

if __name__ == "__main__":

   training = ["Python", 3, [], 5, 2500]
   print(training)
