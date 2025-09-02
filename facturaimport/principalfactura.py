from diccionariofactura import supermercado, iva_porcentaje
from listaytuplafactura import productos
from funcionfactura import imprimir_encabezado, imprimir_factura


def main():
    imprimir_encabezado(supermercado)
    imprimir_factura(productos, iva_porcentaje)


if __name__ == "__main__":
    main()
