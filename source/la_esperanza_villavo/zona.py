# La Esperanza, Villavicencio - Villavotown

BARRIO = [
    (500, -1800),
    (1300, -1800),
    (1300, -1000),
    (500, -1000),
]

CELDAS = [
    ((500, -1800), (900, -1400)),
    ((900, -1800), (1300, -1400)),
    ((500, -1400), (900, -1000)),
    ((900, -1400), (1300, -1000)),
]

def barrio(x, z):
    if 500 <= x <= 1300 and -1800 <= z <= -1000:
        return "la_esperanza_villavo"
    return None
