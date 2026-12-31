# Villa Lorena, Villavicencio - Villavotown

BARRIO = [
    (4300, 2000),
    (5100, 2000),
    (5100, 2800),
    (4300, 2800),
]

CELDAS = [
    ((4300, 2000), (4700, 2400)),
    ((4700, 2000), (5100, 2400)),
    ((4300, 2400), (4700, 2800)),
    ((4700, 2400), (5100, 2800)),
]

def barrio(x, z):
    if 4300 <= x <= 5100 and 2000 <= z <= 2800:
        return "villa_lorena_villavo"
    return None
