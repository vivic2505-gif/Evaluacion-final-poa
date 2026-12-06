# Fase 5 - Problema 3: Control de inventario y reabastecimiento
# Autora: Leidy Viviana Castro Cruz - Ingeniería de Sistemas - UNAD

# Matriz: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["A001", "Cuaderno argollado", 12, 30],
    ["A002", "Lapicero negro", 80, 50],
    ["A003", "Resma de papel carta", 5, 20],
    ["A004", "Marcador borrable", 15, 15],
    ["A005", "Carpeta plastificada", 0, 25],
]


# Función: calcula la cantidad exacta a pedir de un artículo
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# Programa principal: recorre la matriz y muestra el informe
print("INFORME DE REABASTECIMIENTO")
print("-" * 40)

for fila in inventario:
    nombre = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]

    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre:<25} Pedir: {cantidad}")
