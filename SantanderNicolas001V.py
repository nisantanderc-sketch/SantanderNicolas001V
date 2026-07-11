def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Ingrese una opcion dentro de los parametros establecidos")
        except ValueError:
            print("Debe seleccionar una opción válida")



def menu ():
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de prendas por rango de precio")
        print("3. Actualizar precio de prenda")
        print("4. Agregar prenda")
        print("5. Eliminar prenda")
        print("6. Salir")
        print("=====================================")

def unidades_categoria(categoria, d_prendas, d_bodega):
    total = 0
    categoria_buscar = categoria.strip().lower()
    for codigo, datos in d_prendas.items():
        if datos[1].lower() == categoria_buscar:
            if codigo in d_bodega:
                total += d_bodega[codigo][1]
    print(f"El total de unidades disponibles es: {total}")


def busqueda_precio(p_min, p_max, d_prendas, d_bodega):
    resultados = []
    for codigo, datos in d_bodega.items():
        precio = datos[0]
        unidades = datos[1]
        if p_min <= precio <= p_max and unidades > 0:
            if codigo in d_prendas:
                nombre = d_prendas[codigo][0]
                resultados.append(f"{nombre}--{codigo}")
    
    if resultados:
        resultados.sort()
        print(f"Las prendas encontradas son: {resultados}")
    else:
        print("No hay prendas en ese rango de precios.")

def buscar_codigo(codigo, d_prendas, d_bodega):
    return codigo.upper() in d_prendas

def actualizar_precio(codigo, nuevo_precio, d_prendas, d_bodega):
    codigo_up = codigo.upper()
    if buscar_codigo(codigo_up, d_prendas, d_bodega):
        d_bodega[codigo_up][0] = nuevo_precio
        return True
    return False

def validar_no_vacio(texto):
    return texto.strip() != ""

def validar_codigo(codigo, d_prendas, d_bodega):
    if not validar_no_vacio(codigo):
        return False
    return not buscar_codigo(codigo, d_prendas, d_bodega)

def validar_sn(respuesta):
    return respuesta.strip().lower() in ['s', 'n']

def validar_precio_num(precio_str):
    try:
        precio = int(precio_str)
        return precio > 0
    except ValueError:
        return False

def validar_unidades(unidades_str):
    try:
        unidades = int(unidades_str)
        return unidades >= 0
    except ValueError:
        return False

def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, d_prendas, d_bodega):
    codigo_upper = codigo.upper()
    if buscar_codigo(codigo_upper, d_prendas, d_bodega):
        return False
    d_prendas[codigo_upper] = [nombre, categoria, talla, color, material, es_unisex]
    d_bodega[codigo_upper] = [precio, unidades]
    return True

def eliminar_prenda(codigo, d_prendas, d_bodega):
    codigo_upper = codigo.upper()
    if buscar_codigo(codigo_upper, d_prendas, d_bodega):
        del d_prendas[codigo_upper]
        del d_bodega[codigo_upper]
        return True
    return False

def main():
    prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False],
    }

    
    bodega = {
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2],
    
    }

    opcion=-999
    while opcion !=6:
        menu()    
        opcion = leer_opcion()
        match opcion:
            case 1:
                categoria = input("Ingrese categoría a consultar: ")
                unidades_categoria(categoria, prendas, bodega)
            case 2:
                while True:
                    try:
                        p_min = int(input("Ingrese precio mínimo: "))
                        p_max = int(input("Ingrese precio máximo: "))
                        if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                            busqueda_precio(p_min, p_max, prendas, bodega)
                            break
                        else:
                            print("Debe ingresar valores enteros válidos")
                    except ValueError:
                        print("Debe ingresar valores enteros")
            case 3:
                while True:
                    codigo = input("Ingrese código de la prenda: ")
                    while True:
                        try:
                            nuevo_precio = int(input("Ingrese nuevo precio: "))
                            if nuevo_precio > 0:
                                break
                            else:
                                print("El precio debe ser un entero positivo")
                        except ValueError:
                            print("Debe ingresar un valor entero")
                    
                    if actualizar_precio(codigo, nuevo_precio, prendas, bodega):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                    
                    respuesta = input("¿Desea actualizar otro precio (s/n)?: ")
                    if respuesta.strip().lower() != 's':
                        break
            case 4:
                a_codigo = input("Ingrese código de la prenda: ")
                a_nombre = input("Ingrese nombre: ")
                a_categoria = input("Ingrese categoría: ")
                a_talla = input("Ingrese talla: ")
                a_color = input("Ingrese color: ")
                a_material = input("Ingrese material: ")
                a_unisex = input("¿Es unisex? (s/n): ")
                a_precio = input("Ingrese precio: ")
                a_unidades = input("Ingrese unidades: ")
                
                valido = True
                
                if not validar_codigo(a_codigo, prendas, bodega):
                    valido = False
                if not validar_no_vacio(a_nombre):
                    valido = False
                if not validar_no_vacio(a_categoria):
                    valido = False
                if not validar_no_vacio(a_talla):
                    valido = False
                if not validar_no_vacio(a_color):
                    valido = False
                if not validar_no_vacio(a_material):
                    valido = False
                if not validar_sn(a_unisex):
                    valido = False
                if not validar_precio_num(a_precio):
                    valido = False
                if not validar_unidades(a_unidades):
                    valido = False 
                if valido:
                    if agregar_prenda(a_codigo, a_nombre, a_categoria, a_talla, a_color, a_material, a_unisex, a_precio, a_unidades, prendas, bodega):
                        print("Prenda agregada")
                    else:
                        print("El código ya existe")
                else:
                    print("Error: Uno o más datos ingresados son inválidos. No se pudo registrar la prenda.")
            case 5:
                cod_eliminar = input("Ingrese código de la prenda a eliminar: ")
                if eliminar_prenda(cod_eliminar, prendas, bodega):
                    print("Prenda eliminada")
                else:
                    print("El código no existe")
            case 6:
                print("Programa finalizado.")
            case _:
                    print("Opción no válida, intente nuevamente.")    

main()