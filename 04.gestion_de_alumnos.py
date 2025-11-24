
#Sistema de gestión de alumnos usando listas en Python
    # Create Read Update Delete (CRUD) para gestionar alumnos

alumnos = []  # Lista para almacenar los nombres de los alumnos

# Ingresar alumnos

alumno1 = input("Ingrese el nombre del primer alumno: ")
alumno2 = input("Ingrese el nombre del segundo alumno: ")
alumno3 = input("Ingrese el nombre del tercer alumno: ")
alumno4 = input("Ingrese el nombre del cuarto alumno: ")
alumno5 = input("Ingrese el nombre del quinto alumno: ")

# Agregar alumnos a la lista
alumnos.append(alumno1)
alumnos.append(alumno2)
alumnos.append(alumno3)
alumnos.append(alumno4)
alumnos.append(alumno5)

print (f"Lista de alumnos ingresados: {alumnos}")

# Actualizamos con un nuevo alumno para la posición 2
alumnos.insert(1, input("Ingrese el nombre del nuevo alumno para la posición 2: "))
print(f"Lista de alumnos después de la actualización: {alumnos}")

# Removemos el alumno que se reemplazó
alumnos.pop(1)
print(f"Lista de alumnos después de eliminar el alumno en la posición 2: {alumnos}")