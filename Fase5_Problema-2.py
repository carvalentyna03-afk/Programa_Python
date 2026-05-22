
# PROBLEMA 2

Menu_restaurante = [
    {"Nombre producto": "Hamburguesa", "Categoría": "Comida rápida", "Precio base": 18500},
    {"Nombre producto": "Ensalada", "Categoría": "Comida ligera", "Precio base": 15000},
    {"Nombre producto": "Sopa", "Categoría": "Comida ligera", "Precio base": 12000},
    {"Nombre producto": "Coca-Cola", "Categoría": "Bebidas", "Precio base": 5000},
    {"Nombre producto": "Pescado frito", "Categoría": "Plato fuerte", "Precio base": 23000},
    {"Nombre producto": "Pollo asado", "Categoría": "Plato fuerte", "Precio base": 35000}
]

porcentaje_descuento = 0.15
categoria_objetiva = "Plato fuerte"
umbral_precio = 20000


def calcular_descuento(precio_base, porcentaje_descuento):
    return precio_base * porcentaje_descuento


def aplicar_descuento(categoria, precio_base):
    if categoria == categoria_objetiva and precio_base > umbral_precio:
        descuento = calcular_descuento(precio_base, porcentaje_descuento)
        return precio_base - descuento
    else:
        return precio_base


def promocion_descuento(menu_restaurante):
    for producto in menu_restaurante:
        nombre_producto = producto["Nombre producto"]
        categoria = producto["Categoría"]
        precio_base = producto["Precio base"]
        precio_final = aplicar_descuento(categoria, precio_base)

        print(f"Producto: {nombre_producto}")
        print(f"Precio base: ${precio_base}")
        print(f"Precio final: ${precio_final}")
        print("------------------------")


promocion_descuento(Menu_restaurante)

