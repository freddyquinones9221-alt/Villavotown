# Villa Juliana, Villavicencio - Villavotown

BARRIO = [
    (3500, 2000),
    (4300, 2000),
    (4300, 2800),
    (3500, 2800),
]

CELDAS = [
    ((3500, 2000), (3900, 2400)),
    ((3900, 2000), (4300, 2400)),
    ((3500, 2400), (3900, 2800)),
    ((3900, 2400), (4300, 2800)),
]

def barrio(x, z):
    if 3500 <= x <= 4300 and 2000 <= z <= 2800:
        return "villa_juliana_villavo"
    return None
