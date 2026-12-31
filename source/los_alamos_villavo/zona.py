# Los Alamos, Villavicencio - Villavotown

BARRIO = [
    (16500, 2800),
    (17300, 2800),
    (17300, 3600),
    (16500, 3600),
]

CELDAS = [
    ((16500, 2800), (16900, 3200)),
    ((16900, 2800), (17300, 3200)),
    ((16500, 3200), (16900, 3600)),
    ((16900, 3200), (17300, 3600)),
]

def barrio(x, z):
    if 16500 <= x <= 17300 and 2800 <= z <= 3600:
        return "los_alamos_villavo"
    return None
