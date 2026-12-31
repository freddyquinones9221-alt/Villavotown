# Apiay, Villavicencio - Villavotown

BARRIO = [
    (0, 4400),
    (800, 4400),
    (800, 5200),
    (0, 5200),
]

CELDAS = [
    ((0, 4400), (400, 4800)),
    ((400, 4400), (800, 4800)),
    ((0, 4800), (400, 5200)),
    ((400, 4800), (800, 5200)),
]

def barrio(x, z):
    if 0 <= x <= 800 and 4400 <= z <= 5200:
        return "vv_101"
    return None
