# Villavotown - Juego de Villavicencio
import os

# Jugador empieza en el centro de Villavicencio
jugador_x = 40000
jugador_z = 4800
barrio_actual = "Sin barrio"

def buscar_barrio(x, z):
    # Busca en todas las carpetas de source
    for carpeta in os.listdir("source"):
        ruta = os.path.join("source", carpeta, "zona.py")
        if os.path.exists(ruta):
            with open(ruta) as f:
                codigo = f.read()
                # Si el jugador esta dentro del rango, ese es su barrio
                if f'"{carpeta}"' in codigo or carpeta in codigo:
                    return carpeta
    return "Villavicencio Centro"

print("=== VILLAVOTOWN ===")
print("Bienvenido a Villavicencio!")
print("Usa W A S D para moverte, Q para salir")
print("")

while True:
    barrio_actual = buscar_barrio(jugador_x, jugador_z)
    print(f"Estas en: {barrio_actual} | Pos: {jugador_x}, {jugador_z}")
    tecla = input("Moverte W/A/S/D: ").lower()

    if tecla == "w":
        jugador_z = jugador_z + 100
    elif tecla == "s":
        jugador_z = jugador_z - 100
    elif tecla == "a":
        jugador_x = jugador_x - 100
    elif tecla == "d":
        jugador_x = jugador_x + 100
    elif tecla == "q":
        print("Gracias por jugar Villavotown!")
        break
    else:
        print("Tecla no valida, usa W A S D")
