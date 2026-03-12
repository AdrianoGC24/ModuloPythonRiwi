
# PROGRAMA DE REGISTRO DE ESTUDIANTES

lista_estudiantes = []
materias = ("sociales", "matematicas", "biologia", "tecnologia", "ingles")

# ===== REGISTRAR ESTUDIANTES =====
print("=== REGISTRO DE ESTUDIANTES ===\n")

agregar_estudiante = "si"
while agregar_estudiante.lower() == "si":
    nombre_estudiante = input("Ingrese el nombre del estudiante: ").strip()
    
    # Validar que el nombre no esté vacío
    while len(nombre_estudiante) == 0:
        nombre_estudiante = input("El nombre no puede estar vacío. Ingrese el nombre del estudiante: ").strip()
    
    # Crear diccionario para el estudiante
    estudiante = {
        "nombre": nombre_estudiante,
        "materias": {}
    }
    
    # ===== SELECCIONAR MATERIAS Y NOTAS =====
    print(f"\n--- Materias disponibles para {nombre_estudiante} ---")
    seleccionar_materia = "si"
    
    while seleccionar_materia.lower() == "si":
        print("\nMaterias disponibles:")
        for i in range(len(materias)):
            print(f"{i+1}. {materias[i]}")
        
        opcion_materia = input("Seleccione el número de la materia: ").strip()
        
        # Validar que sea un número válido
        while not opcion_materia.isdigit() or int(opcion_materia) < 1 or int(opcion_materia) > len(materias):
            opcion_materia = input("Opción inválida. Ingrese un número entre 1 y " + str(len(materias)) + ": ").strip()
        
        materia_seleccionada = materias[int(opcion_materia) - 1]
        
        # Validar que no esté repetida
        if materia_seleccionada in estudiante["materias"]:
            print(f"La materia {materia_seleccionada} ya fue registrada para este estudiante.")
        else:
            # Pedir la nota
            nota = input(f"Ingrese la nota para {materia_seleccionada} (0-5): ").strip()
            
            # Validar que sea un número válido entre 0 y 5
            while not nota.replace(".", "", 1).isdigit():
                nota = input("Nota inválida. Ingrese la nota para " + materia_seleccionada + " (0-5): ").strip()
            
            nota = float(nota)
            while nota < 0 or nota > 5:
                nota = float(input("La nota debe estar entre 0 y 5. Ingrese nuevamente: ").strip())
            
            estudiante["materias"][materia_seleccionada] = nota
            print(f"Nota registrada: {materia_seleccionada} = {nota}")
        
        seleccionar_materia = input("\n¿Desea agregar otra materia a este estudiante? (si/no): ").strip()
    
    lista_estudiantes.append(estudiante)
    print(f"\nEstudiante {nombre_estudiante} registrado exitosamente.")
    
    agregar_estudiante = input("\n¿Desea agregar otro estudiante? (si/no): ").strip()

# ===== CALCULAR PROMEDIOS =====
print("\n\n=== RESUMEN DE ESTUDIANTES ===\n")

promedio_estudiantes = []

for estudiante in lista_estudiantes:
    nombre = estudiante["nombre"]
    materias_dict = estudiante["materias"]
    
    # Calcular promedio
    if len(materias_dict) > 0:
        suma_notas = 0
        cantidad_materias = 0
        
        for materia, nota in materias_dict.items():
            suma_notas = suma_notas + nota
            cantidad_materias = cantidad_materias + 1
        
        promedio = suma_notas / cantidad_materias
    else:
        promedio = 0
    
    # Guardar estudiante con su promedio
    promedio_estudiantes.append({
        "nombre": nombre,
        "promedio": promedio,
        "materias": materias_dict
    })
    
    # Mostrar información del estudiante
    print(f"Estudiante: {nombre}")
    print(f"  Materias y notas:")
    for materia, nota in materias_dict.items():
        print(f"    - {materia}: {nota}")
    print(f"  Promedio: {promedio:.2f}")
    print()

# ===== ENCONTRAR EL MEJOR ESTUDIANTE =====
if len(promedio_estudiantes) > 0:
    mejor_estudiante = promedio_estudiantes[0]
    
    for estudiante in promedio_estudiantes:
        if estudiante["promedio"] > mejor_estudiante["promedio"]:
            mejor_estudiante = estudiante
    
    print("="*40)
    print(f"🏆 MEJOR ESTUDIANTE: {mejor_estudiante['nombre']}")
    print(f"   Promedio: {mejor_estudiante['promedio']:.2f}")
    print("="*40)
else:
    print("No se registraron estudiantes.")
