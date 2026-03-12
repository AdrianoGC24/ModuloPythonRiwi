vuelos = {
    "AV101": ("Bogota", 5, 300),
    "AV202": ("Medellin", 3, 200),
    "AV303": ("Cartagena", 4, 250),
    "AV404": ("Cali", 2, 220)
}

reservas = []
dinero = 0
#Pedir los datos nombre, asientos, codigo de vuelo al usuario
opcion = "si"
while opcion == "si":
    codigo_vuelo = input ("ingrese el codigo del vuelo: ").upper()
    if vuelos.get(codigo_vuelo):                   #valida que el vuelo exista
        nombre_pasajero = input("Ingrese su Nombre: ")
        cantidad_asientos = int(input("ingrese la cantidad de asientos que requiere: "))
        info_vuelos = vuelos[codigo_vuelo]
        cantidad_asientos_disponibles = vuelos[codigo_vuelo][1]
        if cantidad_asientos>cantidad_asientos_disponibles:
            print("Execdiste el numero maximo de asientos")
        else:
            reservas.append((nombre_pasajero, codigo_vuelo, cantidad_asientos))
            vuelos[codigo_vuelo]=info_vuelos[0], cantidad_asientos_disponibles-cantidad_asientos ,info_vuelos[2]
            dinero += info_vuelos[2]          

    else:
        print("El codigo no está mal escrito o no está registrado")
    opcion = input("Quiere agregar otra reserva? si/no: ")   
    print(reservas)
    print(vuelos)
        
        

        
      

