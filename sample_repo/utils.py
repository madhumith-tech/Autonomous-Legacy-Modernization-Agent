# Python 2 helper functions


def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)  # integer division in Python 2


def clean_name(name):
    return unicode(name).strip().title()
