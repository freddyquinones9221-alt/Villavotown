# El Porvenir, Villavicencio - Villavotown

BARRIO = [
    (1300, -1000),
    (2100, -1000),
    (2100, -200),
    (1300, -200),
]

CELDAS = [
    ((1300, -1000), (1700, -600)),
    ((1700, -1000), (2100, -600)),
    ((1300, -600), (1700, -200)),
    ((1700, -600), (2100, -200)),
]

def barrio(x, z):
    if 1300 <= x <= 2100 and -1000 <= z <= -200:
        return "el_porvenir_villavo"
    return None
