# Datos de Barzal, Villavicencio

NOMBRE = "Barzal"
CIUDAD = "Villavicencio"
DESCRIPCION = "Barrio tradicional de Villavicencio, cerca de la Septima."

PUNTOS = [
    {"nombre": "Parque de Barzal", "x": -900, "z": 0, "tipo": "parque"},
    {"nombre": "Iglesia de Barzal", "x": -1000, "z": -100, "tipo": "iglesia"},
    {"nombre": "Avenida Septima - Barzal", "x": -800, "z": 200, "tipo": "calle"},
    {"nombre": "Cancha de Barzal", "x": -900, "z": 100, "tipo": "cancha"},
]

def datos():
    return {
        "nombre": NOMBRE,
        "ciudad": CIUDAD,
        "descripcion": DESCRIPCION,
        "puntos": PUNTOS,
    }
