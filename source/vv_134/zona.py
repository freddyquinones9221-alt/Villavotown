# Ciudadela San Antonio, Villavicencio - Villavotown

BARRIO = [
    (26400, 4400),
    (27200, 4400),
    (27200, 5200),
    (26400, 5200),
]

CELDAS = [
    ((26400, 4400), (26800, 4800)),
    ((26800, 4400), (27200, 4800)),
    ((26400, 4800), (26800, 5200)),
    ((26800, 4800), (27200, 5200)),
]

def barrio(x, z):
    if 26400 <= x <= 27200 and 4400 <= z <= 5200:
        return "vv_134"
    return None
