# La Alborada, Villavicencio - Villavotown

BARRIO = [
    (2700, 1200),
    (3500, 1200),
    (3500, 2000),
    (2700, 2000),
]

CELDAS = [
    ((2700, 1200), (3100, 1600)),
    ((3100, 1200), (3500, 1600)),
    ((2700, 1600), (3100, 2000)),
    ((3100, 1600), (3500, 2000)),
]

def barrio(x, z):
    if 2700 <= x <= 3500 and 1200 <= z <= 2000:
        return "la_alborada_villavo"
    return None
