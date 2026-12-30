# Fundadores - Datos de edificios y parque
# Villavotown - version simple

# Parque Los Fundadores en el centro
PARQUE = {
    "nombre": "Parque Los Fundadores",
    "x": 0,
    "z": 0,
    "ancho": 120,
    "largo": 120,
}

# Edificios alrededor del parque
EDIFICIOS = [
    {"nombre": "Catedral", "x": -120, "z": -100, "ancho": 40, "largo": 30, "pisos": 3},
    {"nombre": "Gobernacion", "x": 120, "z": -100, "ancho": 50, "largo": 30, "pisos": 4},
    {"nombre": "Casa 1", "x": -150, "z": 50, "ancho": 20, "largo": 20, "pisos": 2},
    {"nombre": "Casa 2", "x": 150, "z": 50, "ancho": 20, "largo": 20, "pisos": 2},
    {"nombre": "Casa 3", "x": -150, "z": 150, "ancho": 20, "largo": 20, "pisos": 2},
    {"nombre": "Casa 4", "x": 150, "z": 150, "ancho": 20, "largo": 20, "pisos": 2},
]

def datos():
    return {"parque": PARQUE, "edificios": EDIFICIOS}
