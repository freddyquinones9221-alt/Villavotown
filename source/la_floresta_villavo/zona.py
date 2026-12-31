# La Floresta, Villavicencio - Villavotown

BARRIO = [
    (11700, 2800),
    (12500, 2800),
    (12500, 3600),
    (11700, 3600),
]

CELDAS = [
    ((11700, 2800), (12100, 3200)),
    ((12100, 2800), (12500, 3200)),
    ((11700, 3200), (12100, 3600)),
    ((12100, 3200), (12500, 3600)),
]

def barrio(x, z):
    if 11700 <= x <= 12500 and 2800 <= z <= 3600:
        return "la_floresta_villavo"
    return None
