# El Remanso, Villavicencio - Villavotown

BARRIO = [
    (2700, 2000),
    (3500, 2000),
    (3500, 2800),
    (2700, 2800),
]

CELDAS = [
    ((2700, 2000), (3100, 2400)),
    ((3100, 2000), (3500, 2400)),
    ((2700, 2400), (3100, 2800)),
    ((3100, 2400), (3500, 2800)),
]

def barrio(x, z):
    if 2700 <= x <= 3500 and 2000 <= z <= 2800:
        return "el_remanso_villavo"
    return None
