# San Benito, Villavicencio - Villavotown

BARRIO = [
    (13300, 2800),
    (14100, 2800),
    (14100, 3600),
    (13300, 3600),
]

CELDAS = [
    ((13300, 2800), (13700, 3200)),
    ((13700, 2800), (14100, 3200)),
    ((13300, 3200), (13700, 3600)),
    ((13700, 3200), (14100, 3600)),
]

def barrio(x, z):
    if 13300 <= x <= 14100 and 2800 <= z <= 3600:
        return "san_benito_villavo"
    return None
