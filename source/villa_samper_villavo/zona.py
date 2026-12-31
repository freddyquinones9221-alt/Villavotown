# Villa Samper, Villavicencio - Villavotown

BARRIO = [
    (300, 2000),
    (1100, 2000),
    (1100, 2800),
    (300, 2800),
]

CELDAS = [
    ((300, 2000), (700, 2400)),
    ((700, 2000), (1100, 2400)),
    ((300, 2400), (700, 2800)),
    ((700, 2400), (1100, 2800)),
]

def barrio(x, z):
    if 300 <= x <= 1100 and 2000 <= z <= 2800:
        return "villa_samper_villavo"
    return None
