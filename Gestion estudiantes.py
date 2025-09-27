def registrar_estudiante(estudiantes):
    nombre = input("Ingrese el nombre del estudiante: ").strip()
    asignatura = input("Ingrese la asignatura inscrita: ").strip()
    try:
        calificacion = float(input("Ingrese la calificación del estudiante: "))
    except ValueError:
        print("Calificación inválida. Debe ser un número.")
        return
    estudiante = (nombre, asignatura, calificacion)  # Tupla con datos del estudiante
    estudiantes.append(estudiante)
    print("Estudiante registrado correctamente.\n")

def listar_estudiantes(estudiantes):
    if not estudiantes:
        print("No hay estudiantes registrados.\n")
        return
    print("Estudiantes registrados:")
    for i, (nombre, asignatura, calificacion) in enumerate(estudiantes, start=1):
        print(f"{i}. Nombre: {nombre}, Asignatura: {asignatura}, Calificación: {calificacion}")
    print()

def buscar_estudiante(estudiantes):
    nombre_buscar = input("Ingrese el nombre del estudiante a buscar: ").strip()
    encontrados = [e for e in estudiantes if e[0].lower() == nombre_buscar.lower()]
    if encontrados:
        for est in encontrados:
            print(f"Nombre: {est[0]}, Asignatura: {est[1]}, Calificación: {est[2]}")
    else:
        print("Estudiante no registrado.\n")

def calcular_promedio(estudiantes):
    if not estudiantes:
        print("No hay estudiantes registrados para calcular el promedio.\n")
        return
    suma = sum(est[2] for est in estudiantes)
    promedio = suma / len(estudiantes)
    print(f"El promedio del curso es: {promedio:.2f}\n")

def menu():
    estudiantes = []  # Lista principal con tuplas
    while True:
        print("------ Menú Sistema de Gestión de Estudiantes ------")
        print("1. Registrar estudiante")
        print("2. Listar estudiantes")
        print("3. Buscar estudiante por nombre")
        print("4. Calcular promedio de calificaciones")
        print("5. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_estudiante(estudiantes)
        elif opcion == "2":
            listar_estudiantes(estudiantes)
        elif opcion == "3":
            buscar_estudiante(estudiantes)
        elif opcion == "4":
            calcular_promedio(estudiantes)
        elif opcion == "5":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida, por favor intente de nuevo.\n")

# Ejecutar programa
menu()
