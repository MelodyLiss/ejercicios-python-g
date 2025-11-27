'''
try:
    numero = int(input("ingrese un número"))
    print("Número v+alido :" , numero)
    
except:
    print("Error: no ingresaste un número válido")

'''
    
#! Ejercicio
    #Pide un número y divídelo entre 5. Si falla, muestra un mensaje claro.
    
def division_cinco(num):
    try:
        num = float(num)
    except ValueError as msg:
        print(f" 🤷‍♀️ El número ingresado no es válido: {msg}")
        return

    try:
        resultado = num / 5
    except Exception as e:
        print(f"Error al dividir: {e}")
        return

    print(f" 😊 {num} / 5 es igual a {resultado} ")
        
    


division_cinco(input("ingrese un número : "))

#Validación de @ en un correo

def validar_email(email):
    if "@" not in email:
        raise ValueError("Email inválido, debe contener '@'.")
    return email

try:
    correo = input("Ingresa tu correo: ")
    correo_validado = validar_email(correo)
    print("Correo válido:", correo_validado)

except ValueError as error:
    print("Error:", error)


validar_email("hola@hola.cl")