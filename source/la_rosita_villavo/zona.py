# La Rosita, Villavicencio - Villavotown

BARRIO = [
    (1100, 2000),
    (1900, 2000),
    (1900, 2800),
    (1100, 2800),
]

CELDAS = [
    ((1100, 2000), (1500, 2400)),
    ((1500, 2000), (1900, 2400)),
    ((1100, 2400), (1500, 2800)),
    ((1500, 2400), (1900, 2800)),
]

def barrio(x, z):
    if 1100 <= x <= 1900 and 2000 <= z <= 2800:
        return "la_rosita_villavo"
    return None
