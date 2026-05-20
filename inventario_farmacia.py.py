# Matriz de medicamentos
# Formato:
# [Codigo, Nombre, Stock Actual, Stock Minimo]

medicamentos = [
    [101, "Paracetamol", 5, 10],
    [102, "Ibuprofeno", 15, 10],
    [103, "Amoxicilina", 3, 8],
    [104, "Vitamina C", 20, 15],
    [105, "Omeprazol", 2, 6]
]

# Funcion para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Titulo del reporte
print("======================================")
print(" REPORTE DE INVENTARIO DE FARMACIA ")
print("======================================")

# Recorrer la matriz
for medicamento in medicamentos:

    codigo = medicamento[0]
    nombre = medicamento[1]
    stock_actual = medicamento[2]
    stock_minimo = medicamento[3]

    # Llamado de la funcion
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    if cantidad_pedir > 0:
        print("Medicamento:", nombre)
        print("Cantidad a pedir:", cantidad_pedir)
        print("----------------------------------")
    else:
        print("Medicamento:", nombre)
        print("Stock suficiente")
        print("----------------------------------")