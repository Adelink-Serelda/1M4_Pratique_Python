from pack.module_23_pytest import cancel_training, add_student
import pytest


def test_cancel_empty_training():
    training = ["Python", 3, [], 5, 2500]
    assert cancel_training(training) is True

def test_add_one_student():
    training = ["Python", 3, [], 5, 2500]
    add_student("Toto", training)
    assert len(training[2]) == 1

def test_training_with_one_student_not_cancelled():
    training = ["Python", 3, [], 5, 2500]
    add_student("Toto", training)
    assert cancel_training(training) is False

def test_training_overcrowed_full_raises_exception():
    training = ["Python", 3, ["Luke", "Leia", "Han", "ben"], 3, 2500]
    with pytest.raises(ValueError):
        add_student("Chewy", training)