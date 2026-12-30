# Fundadores, Villavicencio - Villavotown

BARRIO = [
    (-400, -400),
    (400, -400),
    (400, 400),
    (-400, 400),
]

CELDAS = [
    ((-400, -400), (0, 0)),
    ((0, -400), (400, 0)),
    ((-400, 0), (0, 400)),
    ((0, 0), (400, 400)),
]

def barrio(x, z):
    if -400 <= x <= 400 and -400 <= z <= 400:
        return "fundadores"
    return None
