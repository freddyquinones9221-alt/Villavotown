# Las Américas, Villavicencio - Villavotown

BARRIO = [
    (-1300, 400),
    (-500, 400),
    (-500, 1200),
    (-1300, 1200),
]

CELDAS = [
    ((-1300, 400), (-900, 800)),
    ((-900, 400), (-500, 800)),
    ((-1300, 800), (-900, 1200)),
    ((-900, 800), (-500, 1200)),
]

def barrio(x, z):
    if -1300 <= x <= -500 and 400 <= z <= 1200:
        return "las_americas_villavo"
    return None
