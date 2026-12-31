# El Dorado, Villavicencio - Villavotown

BARRIO = [
    (8500, 2800),
    (9300, 2800),
    (9300, 3600),
    (8500, 3600),
]

CELDAS = [
    ((8500, 2800), (8900, 3200)),
    ((8900, 2800), (9300, 3200)),
    ((8500, 3200), (8900, 3600)),
    ((8900, 3200), (9300, 3600)),
]

def barrio(x, z):
    if 8500 <= x <= 9300 and 2800 <= z <= 3600:
        return "el_dorado_villavo"
    return None
