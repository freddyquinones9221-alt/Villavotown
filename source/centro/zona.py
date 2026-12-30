# Centro, Villavicencio - Villavotown

BARRIO = [
    (-500, -400),
    (500, -400),
    (500, 400),
    (-500, 400),
]

CELDAS = [
    ((-500, -400), (0, 0)),
    ((0, -400), (500, 0)),
    ((-500, 0), (0, 400)),
    ((0, 0), (500, 400)),
]

def barrio(x, z):
    if -500 <= x <= 500 and -400 <= z <= 400:
        return "centro"
    return None
