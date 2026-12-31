# El Caudal, Villavicencio - Villavotown

BARRIO = [
    (1300, 2800),
    (2100, 2800),
    (2100, 3600),
    (1300, 3600),
]

CELDAS = [
    ((1300, 2800), (1700, 3200)),
    ((1700, 2800), (2100, 3200)),
    ((1300, 3200), (1700, 3600)),
    ((1700, 3200), (2100, 3600)),
]

def barrio(x, z):
    if 1300 <= x <= 2100 and 2800 <= z <= 3600:
        return "el_caudal_villavo"
    return None
