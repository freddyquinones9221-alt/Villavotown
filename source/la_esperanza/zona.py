# La Esperanza, Villavicencio - Villavotown

BARRIO = [
    (-1300, -400),
    (-500, -400),
    (-500, 400),
    (-1300, 400),
]

CELDAS = [
    ((-1300, -400), (-900, 0)),
    ((-900, -400), (-500, 0)),
    ((-1300, 0), (-900, 400)),
    ((-900, 0), (-500, 400)),
]

def barrio(x, z):
    if -1300 <= x <= -500 and -400 <= z <= 400:
        return "la_esperanza"
    return None
