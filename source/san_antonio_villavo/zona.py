# San Antonio, Villavicencio - Villavotown

BARRIO = [
    (19700, 2800),
    (20500, 2800),
    (20500, 3600),
    (19700, 3600),
]

CELDAS = [
    ((19700, 2800), (20100, 3200)),
    ((20100, 2800), (20500, 3200)),
    ((19700, 3200), (20100, 3600)),
    ((20100, 3200), (20500, 3600)),
]

def barrio(x, z):
    if 19700 <= x <= 20500 and 2800 <= z <= 3600:
        return "san_antonio_villavo"
    return None
