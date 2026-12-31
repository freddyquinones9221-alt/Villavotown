# El Jardin, Villavicencio - Villavotown

BARRIO = [
    (17300, 2800),
    (18100, 2800),
    (18100, 3600),
    (17300, 3600),
]

CELDAS = [
    ((17300, 2800), (17700, 3200)),
    ((17700, 2800), (18100, 3200)),
    ((17300, 3200), (17700, 3600)),
    ((17700, 3200), (18100, 3600)),
]

def barrio(x, z):
    if 17300 <= x <= 18100 and 2800 <= z <= 3600:
        return "el_jardin_villavo"
    return None
