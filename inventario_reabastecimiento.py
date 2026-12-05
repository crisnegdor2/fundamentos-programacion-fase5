"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (Código: 213022)
Problema 3: Gestión de inventario y cálculo de reabastecimiento.
Autor: Cristian Camilo Negrete Doria

Descripción:
    Herramienta que determina qué artículos de una tienda de tecnología
    necesitan ser reabastecidos y calcula la cantidad exacta a pedir.
    Además, estima el costo del pedido en pesos colombianos (COP).
"""

# ---------------------------------------------------------------------------
# CONSTANTES
# ---------------------------------------------------------------------------
ANCHO_REPORTE = 92

# Índices de las columnas de la matriz de inventario
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


# ---------------------------------------------------------------------------
# FUNCIONES
# ---------------------------------------------------------------------------
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir de un artículo.

    - Si stock_actual < stock_minimo  -> stock_minimo - stock_actual
    - Si stock_actual >= stock_minimo -> 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def calcular_costo_pedido(cantidad, precio_unitario):
    """Calcula el costo total de un pedido (cantidad x precio unitario)."""
    return cantidad * precio_unitario


def formatear_cop(valor):
    """Da formato de pesos colombianos: 1500000 -> $1.500.000"""
    return "$" + f"{valor:,.0f}".replace(",", ".")


def validar_inventario(inventario):
    """
    Recorre la matriz con un ciclo while y verifica que cada fila tenga
    4 campos y que los stocks sean números no negativos.
    Retorna True si todo es válido, False en caso contrario.
    """
    indice = 0
    while indice < len(inventario):
        fila = inventario[indice]

        if len(fila) != 4:
            print(f"Error: la fila {indice + 1} no tiene 4 campos.")
            return False

        if fila[COL_STOCK_ACTUAL] < 0 or fila[COL_STOCK_MINIMO] < 0:
            print(f"Error: la fila {indice + 1} tiene stock negativo.")
            return False

        indice += 1

    return True


def imprimir_encabezado():
    """Imprime el encabezado del informe de reabastecimiento."""
    print("=" * ANCHO_REPORTE)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO - TIENDA DE TECNOLOGÍA")
    print("=" * ANCHO_REPORTE)
    print(
        f"{'Código':<9}{'Artículo':<28}{'Stock':>6}{'Mínimo':>8}"
        f"{'A pedir':>9}{'Precio unit.':>15}{'Costo pedido':>16}"
    )
    print("-" * ANCHO_REPORTE)


def generar_informe(inventario, precios):
    """
    Recorre la matriz con un ciclo for, calcula la cantidad a pedir de
    cada artículo y muestra el informe con totales.
    """
    imprimir_encabezado()

    articulos_a_pedir = 0
    total_unidades = 0
    total_costo = 0

    for articulo in inventario:
        codigo = articulo[COL_CODIGO]
        nombre = articulo[COL_NOMBRE]
        stock_actual = articulo[COL_STOCK_ACTUAL]
        stock_minimo = articulo[COL_STOCK_MINIMO]
        precio = precios[codigo]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        costo = calcular_costo_pedido(cantidad, precio)

        if cantidad > 0:
            articulos_a_pedir += 1
            total_unidades += cantidad
            total_costo += costo

        print(
            f"{codigo:<9}{nombre:<28}{stock_actual:>6}{stock_minimo:>8}"
            f"{cantidad:>9}{formatear_cop(precio):>15}{formatear_cop(costo):>16}"
        )

    print("-" * ANCHO_REPORTE)
    print(f"Artículos que requieren pedido : {articulos_a_pedir} de {len(inventario)}")
    print(f"Total de unidades a solicitar  : {total_unidades}")
    print(f"Costo total estimado del pedido: {formatear_cop(total_costo)}")
    print("=" * ANCHO_REPORTE)


# ---------------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------------
def main():
    # Matriz de inventario (formato exigido por el problema):
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["TEC-001", "Teclado mecánico Redragon", 4, 10],
        ["TEC-002", "Mouse inalámbrico Logitech", 0, 8],
        ["TEC-003", "Monitor LG 24 pulgadas", 5, 5],
        ["TEC-004", "Cable HDMI 2 metros", 12, 20],
        ["TEC-005", "Diadema USB HyperX", 15, 10],
        ["TEC-006", "Memoria USB Kingston 64GB", 25, 15],
    ]

    # Precio unitario en pesos colombianos (COP), referencial, por código
    precios = {
        "TEC-001": 150000,
        "TEC-002": 65000,
        "TEC-003": 620000,
        "TEC-004": 25000,
        "TEC-005": 230000,
        "TEC-006": 38000,
    }

    if validar_inventario(inventario):
        generar_informe(inventario, precios)
    else:
        print("No se puede generar el informe: revise los datos del inventario.")


if __name__ == "__main__":
    main()
