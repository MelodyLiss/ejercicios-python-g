#Imprime un mensaje de saludo en la consola
print("Hola Mundo")

#Imprime información en la consola
print("Hola, soy Lisette")
print("Soy de Santiago")
print("🍊")

#!Variables tipo numéros

entero = 10
decimal = 3.14
suma = entero + 5

print("Suma:", suma )
print("decimal:", decimal)
print("division", entero / 3 + 2)
print("potencia:", entero ** 2)
print("Módulo:", entero % 3)


#!Variables tipo texto

nombre = "Cosme "  # hard code --> valor fijo (codigo duro que no cambia)
apellido = "Fulanito"
nombre_completo = nombre + apellido
ciudad = "Santiago"
mensaje = f"Hola, {nombre_completo} bienvenido {ciudad}."

#!Metódos de cadenas
    #Un método es una función que está asociada a un tipo de dato específico

print(mensaje.upper()) #Convierte el mensaje a mayúsculas
print(mensaje.lower()) #Convierte el mensaje a minúsculas
print(mensaje.replace("a", "@")) #Reemplaza "a" por "@"

#podemos concatenar métodos
print(mensaje.upper().replace("a", "@"))

