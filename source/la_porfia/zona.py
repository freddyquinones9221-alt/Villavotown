# La Porfía, Villavicencio - Villavotown

BARRIO = [
    (-500, 400),
    (500, 400),
    (500, 1200),
    (-500, 1200),
]

CELDAS = [
    ((-500, 400), (0, 800)),
    ((0, 400), (500, 800)),
    ((-500, 800), (0, 1200)),
    ((0, 800), (500, 1200)),
]

def barrio(x, z):
    if -500 <= x <= 500 and 400 <= z <= 1200:
        return "la_porfia"
    return None
