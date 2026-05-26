# Problema 3 - Inventario (Cantidad a pedir)
"""
Nombre del estudiante: Jose Erlein Rincon Silva
CC: 1110477871
Grupo: 213022_851
Programa: Ingeniería Industrial
Código fuente: autoría propia
"""

# Matriz: [Codigo, Nombre, Stock Actual, Stock Minimo]
inventario = [
    ["A001", "Arroz", 8, 15],
    ["A002", "Azucar", 20, 10],
    ["A003", "Aceite", 5, 5],
    ["A004", "Sal", 2, 6],
    ["A005", "Cafe", 0, 12]
]

# Funcion para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Proceso principal usando while y contador
i = 0
print("--- LISTA DE PEDIDOS ---")

while i < len(inventario):
    articulo = inventario[i]
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = calcular_pedido(stock_actual, stock_minimo)

    print(f"Articulo: {nombre} | Cantidad a pedir: {pedido}")

    i += 1

print("-------------------------")
