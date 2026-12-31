# Villa Maria, Villavicencio - Villavotown

BARRIO = [
    (14100, 2800),
    (14900, 2800),
    (14900, 3600),
    (14100, 3600),
]

CELDAS = [
    ((14100, 2800), (14500, 3200)),
    ((14500, 2800), (14900, 3200)),
    ((14100, 3200), (14500, 3600)),
    ((14500, 3200), (14900, 3600)),
]

def barrio(x, z):
    if 14100 <= x <= 14900 and 2800 <= z <= 3600:
        return "villa_maria_villavo"
    return None
