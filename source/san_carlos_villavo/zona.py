# San Carlos, Villavicencio - Villavotown

BARRIO = [
    (-2100, -400),
    (-1300, -400),
    (-1300, 400),
    (-2100, 400),
]

CELDAS = [
    ((-2100, -400), (-1700, 0)),
    ((-1700, -400), (-1300, 0)),
    ((-2100, 0), (-1700, 400)),
    ((-1700, 0), (-1300, 400)),
]

def barrio(x, z):
    if -2100 <= x <= -1300 and -400 <= z <= 400:
        return "san_carlos_villavo"
    return None
