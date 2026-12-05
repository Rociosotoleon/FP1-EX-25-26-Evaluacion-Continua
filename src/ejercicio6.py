def actualiza_stock(ventas: list[tuple[str, int]], stock: dict[str, int]) -> list[tuple[str, int]]:
    """
    Actualiza el stock de productos tras una serie de ventas. Cada venta viene representada por una tupla
    con el nombre del producto y la cantidad vendida. Si una venta intenta vender más unidades de las que hay en stock,
    se vende únicamente la cantidad disponible.

    Además de actualizar el diccionario stock, la función devuelve una lista de tuplas con los nombres de 
    los productos y las cantidades que no han podido ser vendidas por falta de stock.    

    Parámetros:
    ventas (list[tuple[str, int]]): Lista de ventas, cada una representada por una tupla (nombre_producto, cantidad_vendida).
    stock (dict[str, int]): Diccionario con el stock actual de productos.

    Devuelve:
    list[tuple[str, int]]: Lista de tuplas con los nombres de los productos y las cantidades no vendidas por falta de stock.
    """
   
    stock_actualizado = []
    stock_copia = stock.copy()
    for elem in ventas:
        if stock.get(elem[0], 0) < elem[1]:
            stock[elem[0]] = 0
            stock_actualizado.append((elem[0], (elem[1] - stock_copia.get(elem[0], 0))))
        else:
            stock[elem[0]] = (stock[elem[0]] - elem[1])


    return stock_actualizado


stock = {"Manzana": 4, "Pan": 5, "Leche": 1}
ventas = [("Manzana", 5), ("Pan", 3), ("Leche", 2)]
print(actualiza_stock(ventas, stock))