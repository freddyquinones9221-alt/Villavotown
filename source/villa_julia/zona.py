# Villa Julia, Villavicencio - Villavotown

BARRIO = [
    (-1300, -1200),
    (-500, -1200),
    (-500, -400),
    (-1300, -400),
]

CELDAS = [
    ((-1300, -1200), (-900, -800)),
    ((-900, -1200), (-500, -800)),
    ((-1300, -800), (-900, -400)),
    ((-900, -800), (-500, -400)),
]

def barrio(x, z):
    if -1300 <= x <= -500 and -1200 <= z <= -400:
        return "villa_julia"
    return None
