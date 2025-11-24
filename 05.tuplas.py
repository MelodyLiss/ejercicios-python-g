
#! Una tupla es una colección ordenada e inmutable de elementos, que puede contener elementos de diferentes tipos de datos.

# Se definen usando paréntesis () en lugar de corchetes [] como las listas.
# Aceptan duplicados
# Son útiles cuando quieres "proteger" los datos de modificaciones accidentales porque no se pueden cambiar después de su creación.

#!Ejemplo de tuplas

dias_semana = ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo")
print("Días de la semana:", dias_semana)

# Acceder a elementos de la tupla por su índice (comienza en 0)
print("Primer día de la semana:", dias_semana[0])  # Accede al primer día
print("Último día de la semana:", dias_semana[-1])  # Accede al último día

#! Métodos comunes de tuplas
print("Cantidad de días en la tupla:", len(dias_semana))  # Longitud de la tupla
print("Índice de 'Miércoles':", dias_semana.index("Miércoles"))
print("Cantidad de 'Lunes' en la tupla:", dias_semana.count("Lunes"))  # Cuenta cuántas veces aparece un elemento

# dias_semana[0] = "Domingo"  # Esto generará un error porque las tuplas son inmutables
