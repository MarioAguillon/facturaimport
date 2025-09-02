def imprimir_encabezado(supermercado):
    print("*" * 143)
    print(supermercado["nombre"])
    print(f"NIT. {supermercado['nit']}")
    print(
        f"============FACTURA No {supermercado['factura']}====================")


def imprimir_factura(productos, iva_porcentaje):
    subtotal_general = 0
    iva_general = 0
    print("\n========== FACTURA 001==========")
    print(f"{'Producto':<10} {'Cant.':<6} {'P.Unit':<10} {'Subtotal':<10} {'IVA':<10}")
    for nombre, precio, cantidad in productos:
        subtotal = precio * cantidad
        iva = subtotal * iva_porcentaje
        subtotal_general += subtotal
        iva_general += iva
        print(
            f"{nombre:<10} {cantidad:<6} {precio:<10,.2f} {subtotal:<10,.2f} {iva:<10,.2f}")
    total = subtotal_general + iva_general
    print("============================================")
    print(f"{'Subtotal General:':<20} ${subtotal_general:,.2f}")
    print(f"{'IVA Total (19%):':<20} ${iva_general:,.2f}")
    print(f"{'TOTAL A PAGAR:':<20} ${total:,.2f}")
    print("============================================")
