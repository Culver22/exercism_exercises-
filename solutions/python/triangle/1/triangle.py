def triangle(sides):
    for side in sides:
        if side <= 0:
            return False

    sides = sorted(sides)

    if sides[0] + sides[1] <= sides[2]:
        return False

    return True


def equilateral(sides):
    return triangle(sides) and len(set(sides)) == 1


def isosceles(sides):
    return triangle(sides) and len(set(sides)) <= 2


def scalene(sides):
    return triangle(sides) and len(set(sides)) == 3