def validate_age(age):
    if age <= 0:
        return False
    return True


def validate_grade(grade):
    if grade < 1 or grade > 5:
        return False
    return True


def validate_name(name):
    if len(name.strip()) < 2:
        return False
    return True
