# Libertadores, Villavicencio - Villavotown

BARRIO = [
    (500, -400),
    (1300, -400),
    (1300, 400),
    (500, 400),
]

CELDAS = [
    ((500, -400), (900, 0)),
    ((900, -400), (1300, 0)),
    ((500, 0), (900, 400)),
    ((900, 0), (1300, 400)),
]

def barrio(x, z):
    if 500 <= x <= 1300 and -400 <= z <= 400:
        return "libertadores"
    return None
