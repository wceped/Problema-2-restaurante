"""
Fundamentos de Programación (213022) - UNAD
Fase 5 - Evaluación Final POA
Problema 2: Aplicación de promociones a productos de un menú de restaurante
"""

# ---------------------------------------------------------------
# VALORES CONFIGURABLES DE LA PROMOCIÓN (se pueden modificar aquí)
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Platos fuertes"   # Categoría que recibe la promoción
UMBRAL_PRECIO = 20000                   # El precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 15               # Descuento del 15 %

# ---------------------------------------------------------------
# MATRIZ DE PRODUCTOS: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa", "Platos fuertes", 32000],
    ["Pechuga a la plancha", "Platos fuertes", 18000],
    ["Cheesecake de maracuyá", "Postres", 22000],
    ["Sancocho de gallina", "Platos fuertes", 20000],
    ["Limonada natural", "Bebidas", 7000],
    ["Ajiaco santafereño", "Platos fuertes", 28000],
    ["Empanadas (x3)", "Entradas", 9000],
]


# ---------------------------------------------------------------
# FUNCIÓN: calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    # El descuento se aplica SOLO si se cumplen las dos condiciones (AND)
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * PORCENTAJE_DESCUENTO / 100
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base  # No cumple: conserva el precio base
    return precio_final


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
print("MENÚ DEL RESTAURANTE - PROMOCIONES")
print(f"Promoción: {PORCENTAJE_DESCUENTO} % de descuento en '{CATEGORIA_OBJETIVO}' "
      f"con precio base mayor a ${UMBRAL_PRECIO:,}")
print("-" * 72)
print(f"{'Producto':<26}{'Precio base':>14}{'Precio final':>16}   Promoción")
print("-" * 72)

# Ciclo que recorre cada producto (fila) de la matriz
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    if precio_final < precio_base:
        promocion = "Sí (15 %)"
    else:
        promocion = "No"

    print(f"{nombre:<26}{'$' + format(precio_base, ',.0f'):>14}"
          f"{'$' + format(precio_final, ',.0f'):>16}   {promocion}")

print("-" * 72)
