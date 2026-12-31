# El Rosal, Villavicencio - Villavotown

BARRIO = [
    (6100, 2800),
    (6900, 2800),
    (6900, 3600),
    (6100, 3600),
]

CELDAS = [
    ((6100, 2800), (6500, 3200)),
    ((6500, 2800), (6900, 3200)),
    ((6100, 3200), (6500, 3600)),
    ((6500, 3200), (6900, 3600)),
]

def barrio(x, z):
    if 6100 <= x <= 6900 and 2800 <= z <= 3600:
        return "el_rosal_villavo"
    return None
