# La Cabana, Villavicencio - Villavotown

BARRIO = [
    (22100, 2800),
    (22900, 2800),
    (22900, 3600),
    (22100, 3600),
]

CELDAS = [
    ((22100, 2800), (22500, 3200)),
    ((22500, 2800), (22900, 3200)),
    ((22100, 3200), (22500, 3600)),
    ((22500, 3200), (22900, 3600)),
]

def barrio(x, z):
    if 22100 <= x <= 22900 and 2800 <= z <= 3600:
        return "la_cabana_villavo"
    return None
