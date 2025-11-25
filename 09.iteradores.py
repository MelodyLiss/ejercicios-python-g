# Iteradores o loops 
#un iterador es un objeto que se puede iterar sobre, es decir, que se puede recorrer elemento por elemento.

frutas = [
    {"nombre": "manzana", "emoji": "🍎" , "precio": 1000, "cantidad": 3},
    {"nombre": "platano", "emoji": "🍌" , "precio": 1500, "cantidad": 4},
    {"nombre": "guinda", "emoji": "🍒" , "precio": 2000, "cantidad": 5},
    {"nombre": "sandia", "emoji": "🍉" , "precio": 2500, "cantidad": 2},
    {"nombre": "naranja", "emoji": "🍊" , "precio": 3000, "cantidad": 3}
]

#! For loop

total_venta= 0

print("Frutas disponibles:")

for fruta in frutas:
    print(f"{fruta['emoji']} {fruta['nombre']} a ${fruta['precio']} el kilo")
    total_venta += fruta['precio'] * fruta['cantidad']

print(f"El total de la venta es {total_venta}")

