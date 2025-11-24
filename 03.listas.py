
#! Una lista es una colecciรณn ordenada y mutable de elementos, que puede contener elementos de diferentes tipos de datos.

# Crear una lista de frutas
frutas = ["🍊" ,"🍎" , "🍒" ,"🍍","🍈","🍑"] 
print("Lista de frutas:", frutas)

# Acceder a elementos de la lista por su índice (comienza en 0)
print("Primera fruta:", frutas[0])  # Accede a la primera fruta
print("Última fruta:", frutas[-1])  # Accede a la última fruta

#! Metódos comunes de listas

frutas.append("🍎")  # Agrega una fruta al final de la list
print("Después de append:", frutas)

frutas.count("🍎")  # Cuenta cuántas veces aparece una fruta
print ("Cantidad de 🍎:", frutas.count("🍎"))

frutas.remove("🍎")  # Elimina una fruta específica
print("Después de remove:", frutas)  # Se elimina la primera aparición de 🍎

frutas.insert(1, "🍉")  # Inserta una fruta en la posición 1
print("Después de insert:", frutas)

frutas.pop()  # Elimina y devuelve la última fruta
print("Después de pop:", frutas)

frutas.pop(2)  # Podemos eliminar un elemento en una posición específica
print("Después de pop(2):", frutas)

frutas.index("🍍")  # Devuelve el índice de la fruta especificad
print("Índice de 🍍:", frutas.index("🍍"))

frutas.extend(["🍇", "🍓"])  # Agrega múltiples frutas al final de la lista
print("Después de extend:", frutas)

frutas.sort()  # Ordena la lista alfabéticamente
print("Después de sort:", frutas)

frutas.reverse()  # Invierte el orden de la lista
print("Después de reverse:", frutas)

# frutas.clear()  # Elimina todos los elementos de la lista
# print("Después de clear:", frutas)

# Longitud de la lista
print("Número de frutas en la lista:", len(frutas))