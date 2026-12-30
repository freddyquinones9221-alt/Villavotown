# Villa Julia, Villavicencio - Villavotown

BARRIO = [
    (-500, 1200),
    (300, 1200),
    (300, 2000),
    (-500, 2000),
]

CELDAS = [
    ((-500, 1200), (-100, 1600)),
    ((-100, 1200), (300, 1600)),
    ((-500, 1600), (-100, 2000)),
    ((-100, 1600), (300, 2000)),
]

def barrio(x, z):
    if -500 <= x <= 300 and 1200 <= z <= 2000:
        return "villa_julia_villavo"
    return None
