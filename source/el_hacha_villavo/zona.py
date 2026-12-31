# El Hacha, Villavicencio - Villavotown

BARRIO = [
    (-1100, 2800),
    (-300, 2800),
    (-300, 3600),
    (-1100, 3600),
]

CELDAS = [
    ((-1100, 2800), (-700, 3200)),
    ((-700, 2800), (-300, 3200)),
    ((-1100, 3200), (-700, 3600)),
    ((-700, 3200), (-300, 3600)),
]

def barrio(x, z):
    if -1100 <= x <= -300 and 2800 <= z <= 3600:
        return "el_hacha_villavo"
    return None
