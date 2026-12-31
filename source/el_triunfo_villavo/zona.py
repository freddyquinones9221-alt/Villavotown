# El Triunfo, Villavicencio - Villavotown

BARRIO = [
    (15700, 2800),
    (16500, 2800),
    (16500, 3600),
    (15700, 3600),
]

CELDAS = [
    ((15700, 2800), (16100, 3200)),
    ((16100, 2800), (16500, 3200)),
    ((15700, 3200), (16100, 3600)),
    ((16100, 3200), (16500, 3600)),
]

def barrio(x, z):
    if 15700 <= x <= 16500 and 2800 <= z <= 3600:
        return "el_triunfo_villavo"
    return None
