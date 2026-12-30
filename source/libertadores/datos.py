# Datos de Libertadores, Villavicencio

NOMBRE = "Libertadores"
CIUDAD = "Villavicencio"
DESCRIPCION = "Centro de Villavicencio, comercio y vida de la ciudad."

PUNTOS = [
    {"nombre": "Parque Los Libertadores", "x": 900, "z": 0, "tipo": "parque"},
    {"nombre": "Catedral Nuestra Señora del Carmen", "x": 800, "z": -100, "tipo": "iglesia"},
    {"nombre": "Alcaldia de Villavicencio", "x": 1000, "z": 100, "tipo": "edificio"},
    {"nombre": "Calle 38 - Comercio", "x": 900, "z": 200, "tipo": "calle"},
]

def datos():
    return {
        "nombre": NOMBRE,
        "ciudad": CIUDAD,
        "descripcion": DESCRIPCION,
        "puntos": PUNTOS,
    }
