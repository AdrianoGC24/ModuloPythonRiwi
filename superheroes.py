heroes = [
    {"nombre": "Spider-Man", "universo": "Marvel", "poder": "Agilidad", "nivel": 85},
    {"nombre": "Iron Man", "universo": "Marvel", "poder": "Tecnologia", "nivel": 90},
    {"nombre": "Batman", "universo": "DC", "poder": "Inteligencia", "nivel": 88},
    {"nombre": "Superman", "universo": "DC", "poder": "Fuerza", "nivel": 98}
]


print("CREA TU EQUIPO DE SUPER HEROES\n")

for n, heroe in enumerate(heroes, start=1):
    print(f"{n}, {heroe["nombre"]}")
    
equipo = []

while True:

    opcion = input("\nElige el número del héroe (o escribe 'salir'): ")

    if opcion.lower() == "salir":
        break
    
    try:
        opcion = int(opcion)
        if opcion < 1:
            print("No se pueden colocar números negativos o '0'.")
        elif opcion > len(heroes):
            print("El número que ingresaste no coincide con ningún superhéroe.")
        else:
            heroe_elegido = heroes[opcion - 1]
            if heroe_elegido in equipo:
                print("Ese héroe ya está en tu equipo.")
            else:
                equipo.append(heroe_elegido)
                print(f"{heroe_elegido['nombre']} agregado al equipo.")
    except ValueError:
        print("Ingresa el número del superhéroe o 'salir' para terminar el programa.")
        
nivel_total = 0
dc = 0
marvel = 0

for heroe in equipo:
    nivel_total += heroe["nivel"]

    if heroe["universo"] == "DC":
        dc += 1
    else:
        marvel += 1

print("\n--- TU EQUIPO ---")
for h in equipo:
    print(h["nombre"])

print(f"\nNivel total del equipo: {nivel_total}")
print(f"Héroes de DC: {dc}")
print(f"Héroes de Marvel: {marvel}")