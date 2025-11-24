
#! Una funcion es un bloque de codigo reutilizable que realiza una tarea especifica.

# Ejemplo

def suma_enteros (a, b):
    resultado = a + b
    return print(f"La suma de {a} y {b} es: {resultado} ")

suma_enteros(5, 7)

# Declaramos la funcion con def y el nombre de la funcion, seguido de parentesis que pueden incluir parametros.
# Los parametros son valores que se pasan a la funcion para que los utilice en su tarea.
# La palabra clave return se utiliza para devolver un valor desde la funcion al lugar donde fue llamada.
# Los argumentos son los valores reales que se pasan a la funcion cuando se llama. En este caso, 5 y 7 son los argumentos para los parametros a y b.


