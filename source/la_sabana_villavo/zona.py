# La Sabana, Villavicencio - Villavotown

BARRIO = [
    (18100, 2800),
    (18900, 2800),
    (18900, 3600),
    (18100, 3600),
]

CELDAS = [
    ((18100, 2800), (18500, 3200)),
    ((18500, 2800), (18900, 3200)),
    ((18100, 3200), (18500, 3600)),
    ((18500, 3200), (18900, 3600)),
]

def barrio(x, z):
    if 18100 <= x <= 18900 and 2800 <= z <= 3600:
        return "la_sabana_villavo"
    return None
