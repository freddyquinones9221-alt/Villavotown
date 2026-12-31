# El Danubio, Villavicencio - Villavotown

BARRIO = [
    (21300, 2800),
    (22100, 2800),
    (22100, 3600),
    (21300, 3600),
]

CELDAS = [
    ((21300, 2800), (21700, 3200)),
    ((21700, 2800), (22100, 3200)),
    ((21300, 3200), (21700, 3600)),
    ((21700, 3200), (22100, 3600)),
]

def barrio(x, z):
    if 21300 <= x <= 22100 and 2800 <= z <= 3600:
        return "el_danubio_villavo"
    return None
