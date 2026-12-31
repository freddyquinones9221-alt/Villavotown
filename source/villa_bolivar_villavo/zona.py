# Villa Bolívar, Villavicencio - Villavotown

BARRIO = [
    (500, 2800),
    (1300, 2800),
    (1300, 3600),
    (500, 3600),
]

CELDAS = [
    ((500, 2800), (900, 3200)),
    ((900, 2800), (1300, 3200)),
    ((500, 3200), (900, 3600)),
    ((900, 3200), (1300, 3600)),
]

def barrio(x, z):
    if 500 <= x <= 1300 and 2800 <= z <= 3600:
        return "villa_bolivar_villavo"
    return None
