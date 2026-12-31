# La Madrid, Villavicencio - Villavotown

BARRIO = [
    (-1300, 2000),
    (-500, 2000),
    (-500, 2800),
    (-1300, 2800),
]

CELDAS = [
    ((-1300, 2000), (-900, 2400)),
    ((-900, 2000), (-500, 2400)),
    ((-1300, 2400), (-900, 2800)),
    ((-900, 2400), (-500, 2800)),
]

def barrio(x, z):
    if -1300 <= x <= -500 and 2000 <= z <= 2800:
        return "la_madrid_villavo"
    return None
