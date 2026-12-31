# El Topacio, Villavicencio - Villavotown

BARRIO = [
    (-500, 2000),
    (300, 2000),
    (300, 2800),
    (-500, 2800),
]

CELDAS = [
    ((-500, 2000), (-100, 2400)),
    ((-100, 2000), (300, 2400)),
    ((-500, 2400), (-100, 2800)),
    ((-100, 2400), (300, 2800)),
]

def barrio(x, z):
    if -500 <= x <= 300 and 2000 <= z <= 2800:
        return "el_topacio_villavo"
    return None
