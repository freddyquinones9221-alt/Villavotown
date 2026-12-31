# San Pablo, Villavicencio - Villavotown

BARRIO = [
    (5300, 2800),
    (6100, 2800),
    (6100, 3600),
    (5300, 3600),
]

CELDAS = [
    ((5300, 2800), (5700, 3200)),
    ((5700, 2800), (6100, 3200)),
    ((5300, 3200), (5700, 3600)),
    ((5700, 3200), (6100, 3600)),
]

def barrio(x, z):
    if 5300 <= x <= 6100 and 2800 <= z <= 3600:
        return "san_pablo_villavo"
    return None
