# El Buque, Villavicencio - Villavotown

BARRIO = [
    (500, -1200),
    (1300, -1200),
    (1300, -400),
    (500, -400),
]

CELDAS = [
    ((500, -1200), (900, -800)),
    ((900, -1200), (1300, -800)),
    ((500, -800), (900, -400)),
    ((900, -800), (1300, -400)),
]

def barrio(x, z):
    if 500 <= x <= 1300 and -1200 <= z <= -400:
        return "el_buque"
    return None
