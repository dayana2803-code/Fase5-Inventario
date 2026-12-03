#Código fuente: autoría propia
#Karen Dayana Ramirez Mora 
#213022_1116
#Ingeniería de Sistemas

inventario = [
    #[código, nombre, stock_actual, stock_minimo]
    [100, "Agujas", 0, 10],
    [101, "Hilos", 4, 10],
    [102, "Tijeras", 5, 10],
    [103,"Botones",2,10],
    [104,"Cremalleras",1,10] 
]

def Surtir (Stock_actual,stock_minimo):
    if Stock_actual < stock_minimo:
        return stock_minimo - Stock_actual
    else:
        return 0

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad_a_surtir = Surtir(stock_actual, stock_minimo)
    
    if cantidad_a_surtir > 0:
        print(f"Artículo: {nombre} (Código: {codigo}) - Cantidad a solicitar: {cantidad_a_surtir} unidades de {nombre}")
    else:
        print(f"Artículo: {nombre} (Código: {codigo}) - Cantidad a solicitar: 0 unidades de {nombre}")