# Ciudad Porfia, Villavicencio - Villavotown

BARRIO = [
    (-1300, 1200),
    (-500, 1200),
    (-500, 2000),
    (-1300, 2000),
]

CELDAS = [
    ((-1300, 1200), (-900, 1600)),
    ((-900, 1200), (-500, 1600)),
    ((-1300, 1600), (-900, 2000)),
    ((-900, 1600), (-500, 2000)),
]

def barrio(x, z):
    if -1300 <= x <= -500 and 1200 <= z <= 2000:
        return "ciudad_porfia_villavo"
    return None
