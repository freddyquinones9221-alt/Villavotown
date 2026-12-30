# El Recreo, Villavicencio - Villavotown

BARRIO = [
    (1300, -1200),
    (2100, -1200),
    (2100, -400),
    (1300, -400),
]

CELDAS = [
    ((1300, -1200), (1700, -800)),
    ((1700, -1200), (2100, -800)),
    ((1300, -800), (1700, -400)),
    ((1700, -800), (2100, -400)),
]

def barrio(x, z):
    if 1300 <= x <= 2100 and -1200 <= z <= -400:
        return "el_recreo"
    return None
