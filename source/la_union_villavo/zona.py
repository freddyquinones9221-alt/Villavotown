# La Union, Villavicencio - Villavotown

BARRIO = [
    (14900, 2800),
    (15700, 2800),
    (15700, 3600),
    (14900, 3600),
]

CELDAS = [
    ((14900, 2800), (15300, 3200)),
    ((15300, 2800), (15700, 3200)),
    ((14900, 3200), (15300, 3600)),
    ((15300, 3200), (15700, 3600)),
]

def barrio(x, z):
    if 14900 <= x <= 15700 and 2800 <= z <= 3600:
        return "la_union_villavo"
    return None
