# La Nohora, Villavicencio - Villavotown

BARRIO = [
    (-1900, 2800),
    (-1100, 2800),
    (-1100, 3600),
    (-1900, 3600),
]

CELDAS = [
    ((-1900, 2800), (-1500, 3200)),
    ((-1500, 2800), (-1100, 3200)),
    ((-1900, 3200), (-1500, 3600)),
    ((-1500, 3200), (-1100, 3600)),
]

def barrio(x, z):
    if -1900 <= x <= -1100 and 2800 <= z <= 3600:
        return "la_nohora_villavo"
    return None
