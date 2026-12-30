# El Manantial, Villavicencio - Villavotown

BARRIO = [
    (-2100, 2000),
    (-1300, 2000),
    (-1300, 2800),
    (-2100, 2800),
]

CELDAS = [
    ((-2100, 2000), (-1700, 2400)),
    ((-1700, 2000), (-1300, 2400)),
    ((-2100, 2400), (-1700, 2800)),
    ((-1700, 2400), (-1300, 2800)),
]

def barrio(x, z):
    if -2100 <= x <= -1300 and 2000 <= z <= 2800:
        return "el_manantial_villavo"
    return None
