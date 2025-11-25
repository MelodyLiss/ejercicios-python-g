
#! Una funcion es un bloque de codigo reutilizable que realiza una tarea especifica.
# Declaramos la funcion con def y el nombre de la funcion, seguido de parentesis que pueden incluir parametros.
# Los parametros son valores que se pasan a la funcion para que los utilice en su tarea.
# La palabra clave return se utiliza para devolver un valor desde la funcion al lugar donde fue llamada.
# Los argumentos son los valores reales que se pasan a la funcion cuando se llama. En este caso, 5 y 7 son los argumentos para los parametros a y b.


#<> Ejemplo

def suma_enteros (a, b):
    resultado = a + b
    return print(f"La suma de {a} y {b} es: {resultado} ")

suma_enteros(5, 7)

# Ejemplo de una función que no recibe parámetros y no devuelve ningún valor
def mensaje_bienvenida():
    print("¡Bienvenid@ a nuestro programa!")

mensaje_bienvenida()

print("=====================================================================================")

def saludo_contabiliza_dias_con_con_edad(nombre,edad):
    DIAS_ANIO = 365
    dias_totales = DIAS_ANIO * edad
    print(f"Hola , {nombre}! Han pasado aproximadamente {dias_totales} desde que naciste")

nombre = "Tricia"
edad = 10

saludo_contabiliza_dias_con_con_edad(nombre , edad)

#Es recomendable tener funciones que hagan algo especifico y no mesclar funcionalidades en una sola
#Como en este ejemplo que hace un saludo y a la vez un calculo de edad.

print("=====================================================================================")

def calculo_años_por_edad(edad):
    DIAS_ANIO = 365
    dias_totales = DIAS_ANIO * edad
    return dias_totales

def saludo(nombre, edad):
    DIAS_ANIO = 365
    dias_totales = calculo_años_por_edad(edad)
    print(f"Hola , {nombre}! Han pasado aproximadamente {dias_totales} desde que naciste")

saludo("Tricia",10)

#En este caso primero se hizo la lógica para el calculo de dias 
#y luego en la del saludo invocamos dicha función .

print("=====================================================================================")


