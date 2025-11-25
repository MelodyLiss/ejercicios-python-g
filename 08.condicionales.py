
#! Condicionales
# un condicional es una estructura que permite ejecutar cierto código si se cumple una condición
# utilizamos if para verificar una condición , 
# else para ejecutar un código si no se cumple la condición y
# else if para verificar otra condición
#En este tipo de condicinal podemos evaluar si una considición cumple con varios criterios

#<> Ejemplo

MAYOR_EDAD = 18
edad = input("Ingrese su edad:")

if int(edad) > MAYOR_EDAD:
    print("Eres mayor de edad 👴")
elif int(edad) == MAYOR_EDAD:
    print("Wow , tienes justo 18 años 👲 ¡Eres mayor de edad")
else :
    print("Eres menor de edad 👶")


#! Otro condicianal seria el switch case
# El switch case es una estructura que permite ejecutar cierto código si se cumple una condición
# A diferencia de los if , else y else if , el switch case se utiliza para verificar si una variable es igual a cierto valor

#por ejemplo


match switch:
    case "Hola":
        print("Hola")
    case "Adios":
        print("Adios")
    case _:
        print("No se que es")
