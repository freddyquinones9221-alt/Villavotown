# El Barzal, Villavicencio - Villavotown

BARRIO = [
    (10900, 2800),
    (11700, 2800),
    (11700, 3600),
    (10900, 3600),
]

CELDAS = [
    ((10900, 2800), (11300, 3200)),
    ((11300, 2800), (11700, 3200)),
    ((10900, 3200), (11300, 3600)),
    ((11300, 3200), (11700, 3600)),
]

def barrio(x, z):
    if 10900 <= x <= 11700 and 2800 <= z <= 3600:
        return "el_barzal_villavo"
    return None
