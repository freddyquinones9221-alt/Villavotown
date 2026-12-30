# La Reliquia, Villavicencio - Villavotown

BARRIO = [
    (1100, 1200),
    (1900, 1200),
    (1900, 2000),
    (1100, 2000),
]

CELDAS = [
    ((1100, 1200), (1500, 1600)),
    ((1500, 1200), (1900, 1600)),
    ((1100, 1600), (1500, 2000)),
    ((1500, 1600), (1900, 2000)),
]

def barrio(x, z):
    if 1100 <= x <= 1900 and 1200 <= z <= 2000:
        return "la_reliquia_villavo"
    return None
