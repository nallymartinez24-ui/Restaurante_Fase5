#Universidad: Nacional Abierta y a Distancia UNAD
#Fase 5: Evaluacion Final POA
#Curso: Fundamentos de Programación
#Estudiante: Nayith Martinez Romero
#Grupo: 41

# Crear Matriz Restaurante
menu = [["Hamburguesa", "Comida Rapida", 20000],
         ["Pizza", "Comida Rapida", 25000],
         ["Brownie", "Postres", 12000],
         ["Limonadas", "Bebidas", 8000],
         ["sopas y arroz", "Platos Fuertes", 30000],
         ["Helados", "Postres", 15000]]

#Definir caterogia y precicio minimo
categoria_minima = "Postres"
precio_minimo = 12000

#Crear funcion para calcular el precio final
def calcular_precio_final(categoria, precio):
    if categoria == categoria_minima and precio > precio_minimo:
        return precio * 0.85  # Aplicar descuento del 15%
    else:
        return precio
    
#Mostrar los resultados   
print("Menu del Restaurante:")  
print("----------------------")

for producto in menu:
    nombre, categoria, precio = producto
    precio_final = calcular_precio_final(categoria, precio)
    print("producto:", nombre)
    print("precio base: $", precio)
    print("precio final: $", round(precio_final,))

print("----------------------")
