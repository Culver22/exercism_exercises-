def square(number):
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
        
    if number <= 1:
        return 1
    else:
        return 2 * square(number - 1)


def total(number=64):
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
        
    if number <= 1:
        return 1
    else:
        return square(number) + total(number - 1)
