# El Estero, Villavicencio - Villavotown

BARRIO = [
    (-300, 2800),
    (500, 2800),
    (500, 3600),
    (-300, 3600),
]

CELDAS = [
    ((-300, 2800), (100, 3200)),
    ((100, 2800), (500, 3200)),
    ((-300, 3200), (100, 3600)),
    ((100, 3200), (500, 3600)),
]

def barrio(x, z):
    if -300 <= x <= 500 and 2800 <= z <= 3600:
        return "el_estero_villavo"
    return None
