# San Isidro, Villavicencio - Villavotown

BARRIO = [
    (-500, -1200),
    (500, -1200),
    (500, -400),
    (-500, -400),
]

CELDAS = [
    ((-500, -1200), (0, -800)),
    ((0, -1200), (500, -800)),
    ((-500, -800), (0, -400)),
    ((0, -800), (500, -400)),
]

def barrio(x, z):
    if -500 <= x <= 500 and -1200 <= z <= -400:
        return "san_isidro"
    return None
