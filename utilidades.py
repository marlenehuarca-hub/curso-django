def precio_con_iva(precio, iva=4):# bucle condicional para calcular el precio final con IVA
    return round(precio * (1 + iva/100), 2) # se redondea el resultado a 2 decimales

def buscar(catalogo, texto):# bucle condicional para buscar un libro en el catálogo
    resultado = []# se crea una lista vacía para almacenar los resultados de la búsqueda
    for libro in catalogo:# bucle for para recorrer el catálogo
        if texto.lower() in libro["titulo"].lower():# bucle condicional para buscar un libro en el catálogo
            resultado.append(libro)# se agrega el libro a la lista de resultados
    return resultado# se retorna la lista de resultados

