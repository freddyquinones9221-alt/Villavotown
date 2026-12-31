# Montecarlo, Villavicencio - Villavotown

BARRIO = [
    (18900, 2800),
    (19700, 2800),
    (19700, 3600),
    (18900, 3600),
]

CELDAS = [
    ((18900, 2800), (19300, 3200)),
    ((19300, 2800), (19700, 3200)),
    ((18900, 3200), (19300, 3600)),
    ((19300, 3200), (19700, 3600)),
]

def barrio(x, z):
    if 18900 <= x <= 19700 and 2800 <= z <= 3600:
        return "montecarlo_villavo"
    return None
