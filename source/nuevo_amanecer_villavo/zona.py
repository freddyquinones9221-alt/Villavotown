# Nuevo Amanecer, Villavicencio - Villavotown

BARRIO = [
    (-4300, 2800),
    (-3500, 2800),
    (-3500, 3600),
    (-4300, 3600),
]

CELDAS = [
    ((-4300, 2800), (-3900, 3200)),
    ((-3900, 2800), (-3500, 3200)),
    ((-4300, 3200), (-3900, 3600)),
    ((-3900, 3200), (-3500, 3600)),
]

def barrio(x, z):
    if -4300 <= x <= -3500 and 2800 <= z <= 3600:
        return "nuevo_amanecer_villavo"
    return None
