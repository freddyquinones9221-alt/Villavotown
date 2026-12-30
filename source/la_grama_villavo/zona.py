# La Grama, Villavicencio - Villavotown

BARRIO = [
    (-500, -2000),
    (500, -2000),
    (500, -1200),
    (-500, -1200),
]

CELDAS = [
    ((-500, -2000), (0, -1600)),
    ((0, -2000), (500, -1600)),
    ((-500, -1600), (0, -1200)),
    ((0, -1600), (500, -1200)),
]

def barrio(x, z):
    if -500 <= x <= 500 and -2000 <= z <= -1200:
        return "la_grama_villavo"
    return None
