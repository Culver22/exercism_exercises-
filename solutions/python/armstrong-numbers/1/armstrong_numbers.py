def is_armstrong_number(number):

    digits = [int(digit) for digit in str(number)]

    power = len(digits)

    total = 0
    
    for x in digits:
        total += x**power

    if total == number:
        return True
    return False 

