# El Emporio, Villavicencio - Villavotown

BARRIO = [
    (3700, 2800),
    (4500, 2800),
    (4500, 3600),
    (3700, 3600),
]

CELDAS = [
    ((3700, 2800), (4100, 3200)),
    ((4100, 2800), (4500, 3200)),
    ((3700, 3200), (4100, 3600)),
    ((4100, 3200), (4500, 3600)),
]

def barrio(x, z):
    if 3700 <= x <= 4500 and 2800 <= z <= 3600:
        return "el_emporio_villavo"
    return None
