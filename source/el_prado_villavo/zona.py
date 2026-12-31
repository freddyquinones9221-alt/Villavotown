# El Prado, Villavicencio - Villavotown

BARRIO = [
    (2900, 2800),
    (3700, 2800),
    (3700, 3600),
    (2900, 3600),
]

CELDAS = [
    ((2900, 2800), (3300, 3200)),
    ((3300, 2800), (3700, 3200)),
    ((2900, 3200), (3300, 3600)),
    ((3300, 3200), (3700, 3600)),
]

def barrio(x, z):
    if 2900 <= x <= 3700 and 2800 <= z <= 3600:
        return "el_prado_villavo"
    return None
