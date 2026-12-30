# Las Camelias, Villavicencio - Villavotown

BARRIO = [
    (500, 1200),
    (1300, 1200),
    (1300, 2000),
    (500, 2000),
]

CELDAS = [
    ((500, 1200), (900, 1600)),
    ((900, 1200), (1300, 1600)),
    ((500, 1600), (900, 2000)),
    ((900, 1600), (1300, 2000)),
]

def barrio(x, z):
    if 500 <= x <= 1300 and 1200 <= z <= 2000:
        return "las_camelias"
    return None
