#7 restaurante "el sabor colombiano"
while True:
        print ( " === bienvenido al restaurante ===")
        eleccion_menu = input( " solo tenemos disponible el menu de $12000 si/ no para pedirlo :  ").lower()
        if eleccion_menu == "si":
                menu = 12000
        
        else:
                print(" fue un gusto, feliz dia ")
                continue
        eleccion_bebidas = input( " le quieres agregar una bebida si/no :   ").lower()
        if eleccion_bebidas == "si":
                bebida = 3000
        elif eleccion_bebidas == "no":
                bebida = 0
        else:
                print(" dato invalido ") 
                continue
        print(" se le aplicara el IVA del 8% ")
        total_sinIva = menu + bebida
        iva = 1.08
        total = total_sinIva * iva 
        print(f" total a pagar con Iva es ${total:.0f}")
        break