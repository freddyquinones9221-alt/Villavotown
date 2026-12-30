# El Buque, Villavicencio - Villavotown

BARRIO = [
    (1300, 400),
    (2100, 400),
    (2100, 1200),
    (1300, 1200),
]

CELDAS = [
    ((1300, 400), (1700, 800)),
    ((1700, 400), (2100, 800)),
    ((1300, 800), (1700, 1200)),
    ((1700, 800), (2100, 1200)),
]

def barrio(x, z):
    if 1300 <= x <= 2100 and 400 <= z <= 1200:
        return "el_buque_villavo"
    return None
