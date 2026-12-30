# El Recreo, Villavicencio - Villavotown

BARRIO = [
    (1900, 1200),
    (2700, 1200),
    (2700, 2000),
    (1900, 2000),
]

CELDAS = [
    ((1900, 1200), (2300, 1600)),
    ((2300, 1200), (2700, 1600)),
    ((1900, 1600), (2300, 2000)),
    ((2300, 1600), (2700, 2000)),
]

def barrio(x, z):
    if 1900 <= x <= 2700 and 1200 <= z <= 2000:
        return "el_recreo_villavo"
    return None
