# Villa del Carmen, Villavicencio - Villavotown

BARRIO = [
    (22900, 2800),
    (23700, 2800),
    (23700, 3600),
    (22900, 3600),
]

CELDAS = [
    ((22900, 2800), (23300, 3200)),
    ((23300, 2800), (23700, 3200)),
    ((22900, 3200), (23300, 3600)),
    ((23300, 3200), (23700, 3600)),
]

def barrio(x, z):
    if 22900 <= x <= 23700 and 2800 <= z <= 3600:
        return "villa_del_carmen_villavo"
    return None
