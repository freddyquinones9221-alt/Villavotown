# La Esmeralda, Villavicencio - Villavotown

BARRIO = [
    (6900, 2800),
    (7700, 2800),
    (7700, 3600),
    (6900, 3600),
]

CELDAS = [
    ((6900, 2800), (7300, 3200)),
    ((7300, 2800), (7700, 3200)),
    ((6900, 3200), (7300, 3600)),
    ((7300, 3200), (7700, 3600)),
]

def barrio(x, z):
    if 6900 <= x <= 7700 and 2800 <= z <= 3600:
        return "la_esmeralda_villavo"
    return None
