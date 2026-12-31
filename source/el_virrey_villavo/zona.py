# El Virrey, Villavicencio - Villavotown

BARRIO = [
    (2100, 2800),
    (2900, 2800),
    (2900, 3600),
    (2100, 3600),
]

CELDAS = [
    ((2100, 2800), (2500, 3200)),
    ((2500, 2800), (2900, 3200)),
    ((2100, 3200), (2500, 3600)),
    ((2500, 3200), (2900, 3600)),
]

def barrio(x, z):
    if 2100 <= x <= 2900 and 2800 <= z <= 3600:
        return "el_virrey_villavo"
    return None
