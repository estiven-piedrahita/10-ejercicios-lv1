9# supermercado "AhorroMax"
# Precio unitario
precio_unitario = 2000


try:
    unidades = int(input("Ingrese la cantidad de productos: "))

    if unidades <= 0:
        print(" La cantidad debe ser mayor que 0.")
    else:
      
        subtotal = unidades * precio_unitario

        if unidades >= 30:
            descuento = subtotal * 0.15
        elif unidades >= 10:
            descuento = subtotal *  0.05
        else:
            descuento = 0.0

        total_descuento = subtotal - descuento

        
        if total_descuento < 50000:
            envio = 5000
        else:
            envio = 0

        total_final = total_descuento + envio

        
        print("\n--- RESUMEN DE COMPRA ---")
        print(f"Unidades compradas: {unidades}")
        print(f"Subtotal: ${subtotal:,.0f}")
        print(f"Descuento aplicado: {descuento:,.0f}%")
        print(f"Total con descuento: ${total_descuento:,.0f}")
        print(f"Envío: ${envio:,.0f}")
        print(f"TOTAL A PAGAR: ${total_final:,.0f}")

except ValueError:
    print(" Error: Debe ingresar un número entero válido.") 
