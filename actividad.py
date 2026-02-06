carreras = ("Ingeniería de Software", "Contabilidad", "Derecho")

personas = [
    ("Juan", "Pérez", 38, 0),
    ("Carlos", "Santana", 29, 1),
    ("Raúl", "Sosa", 19, 2)
]

estudiantes = []

for _ in range(5):
    print("agrege los datos:")
    nombre = input("nombre: ")
    apellido = input("apellido: ")
    edad = int(input("edad: "))
    carrera = int(input("número de carrera (0=Software, 1=Contabilidad, 2=Derecho): "))

    persona = (nombre, apellido, edad, carrera)
    personas.append(persona)

for persona in personas:
    nombre = persona[0]
    apellido = persona[1]
    edad = persona[2]
    indice_carrera = persona[3]

    nombre_carrera = carreras[indice_carrera]

    estudiante = {
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad,
        "carrera": nombre_carrera
    }

    estudiantes.append(estudiante)
    
print("\nLista final de estudiantes:\n")

for est in estudiantes:
    print(est["nombre"], est["apellido"], "tiene", est["edad"], "años y estudia", est["carrera"])