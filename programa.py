# -------------------------------------------------------------------------
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Cristian Camilo Barragan Perdomo
# Programa: Ingeniería de Sistemas - UNAD
# Problema Seleccionado: Problema 2 (Menú de Restaurante con Promoción)
# -------------------------------------------------------------------------

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Módulo (función) para calcular el precio final de un producto.
    Aplica un 15% de descuento si cumple con la categoría objetivo
    y su precio base es estrictamente mayor al umbral definido.
    """
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Lógica de Negocio: Validar condiciones para el descuento
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        # Se mantiene el precio base si no se cumplen las condiciones
        precio_final = precio_base
        
    return precio_final


def main():
    print("=========================================================")
    print("      SISTEMA DE GESTIÓN DE PRECIOS - RESTAURANTE        ")
    print("=========================================================\n")
    
    # Matriz inicializadora con al menos 6 productos de diversas categorías.
    # Estructura: [Nombre del Producto, Categoría, Precio Base]
    menu_restaurante = [
        ["Hamburguesa Gourmet", "Plato Fuerte", 25000],
        ["Filete de Pollo", "Plato Fuerte", 18000],
        ["Pizza Personal", "Plato Fuerte", 14000],
        ["Limonada Cerezada", "Bebidas", 8500],
        ["Jugo de Mango", "Bebidas", 5000],
        ["Tres Leches", "Postres", 9500]
    ]
    
    # Definición de los parámetros de la promoción
    categoria_promocion = "Plato Fuerte"
    umbral_minimo_precio = 15000
    
    print(# Criterios aplicados en pantalla
        f"--- Configuración de la Promoción ---\n"
        f"Categoría objetivo: {categoria_promocion}\n"
        f"Umbral de precio mínimo: ${umbral_minimo_precio:,} COP\n"
        f"Descuento a aplicar: 15%\n"
    )
    print("=========================================================")
    print(f"{'PRODUCTO':<25} | {'CATEGORÍA':<15} | {'P. BASE':<10} | {'P. FINAL':<10}")
    print("---------------------------------------------------------")
    
    # Recorrido de la matriz para procesar cada producto
    for producto in menu_restaurante:
        nombre_prod = producto[0]
        cat_prod = producto[1]
        precio_base_prod = producto[2]
        
        # Llamado al módulo/función para aplicar la lógica de negocio
        precio_final_prod = calcular_precio_final(producto, categoria_promocion, umbral_minimo_precio)
        
        # Salida: Mostrar cada producto, su precio base y el precio final
        print(f"{nombre_prod:<25} | {cat_prod:<15} | ${precio_base_prod:<9,} | ${precio_final_prod:<9,}")
        
    print("=========================================================")


# Punto de entrada del programa estructurado
if __name__ == "__main__":
    main()