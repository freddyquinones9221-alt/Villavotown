# Popular, Villavicencio - Villavotown

BARRIO = [
    (500, 400),
    (1300, 400),
    (1300, 1200),
    (500, 1200),
]

CELDAS = [
    ((500, 400), (900, 800)),
    ((900, 400), (1300, 800)),
    ((500, 800), (900, 1200)),
    ((900, 800), (1300, 1200)),
]

def barrio(x, z):
    if 500 <= x <= 1300 and 400 <= z <= 1200:
        return "popular"
    return None
