# La Victoria, Villavicencio - Villavotown

BARRIO = [
    (4500, 2800),
    (5300, 2800),
    (5300, 3600),
    (4500, 3600),
]

CELDAS = [
    ((4500, 2800), (4900, 3200)),
    ((4900, 2800), (5300, 3200)),
    ((4500, 3200), (4900, 3600)),
    ((4900, 3200), (5300, 3600)),
]

def barrio(x, z):
    if 4500 <= x <= 5300 and 2800 <= z <= 3600:
        return "la_victoria_villavo"
    return None
