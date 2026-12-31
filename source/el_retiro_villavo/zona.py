# El Retiro, Villavicencio - Villavotown

BARRIO = [
    (12500, 2800),
    (13300, 2800),
    (13300, 3600),
    (12500, 3600),
]

CELDAS = [
    ((12500, 2800), (12900, 3200)),
    ((12900, 2800), (13300, 3200)),
    ((12500, 3200), (12900, 3600)),
    ((12900, 3200), (13300, 3600)),
]

def barrio(x, z):
    if 12500 <= x <= 13300 and 2800 <= z <= 3600:
        return "el_retiro_villavo"
    return None
