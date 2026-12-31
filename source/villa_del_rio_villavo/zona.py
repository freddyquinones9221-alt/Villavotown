# Villa del Rio, Villavicencio - Villavotown

BARRIO = [
    (-3500, 2800),
    (-2700, 2800),
    (-2700, 3600),
    (-3500, 3600),
]

CELDAS = [
    ((-3500, 2800), (-3100, 3200)),
    ((-3100, 2800), (-2700, 3200)),
    ((-3500, 3200), (-3100, 3600)),
    ((-3100, 3200), (-2700, 3600)),
]

def barrio(x, z):
    if -3500 <= x <= -2700 and 2800 <= z <= 3600:
        return "villa_del_rio_villavo"
    return None
