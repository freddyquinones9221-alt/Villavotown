# Santa Helena, Villavicencio - Villavotown

BARRIO = [
    (7700, 2800),
    (8500, 2800),
    (8500, 3600),
    (7700, 3600),
]

CELDAS = [
    ((7700, 2800), (8100, 3200)),
    ((8100, 2800), (8500, 3200)),
    ((7700, 3200), (8100, 3600)),
    ((8100, 3200), (8500, 3600)),
]

def barrio(x, z):
    if 7700 <= x <= 8500 and 2800 <= z <= 3600:
        return "santa_helena_villavo"
    return None
