# 5 libreria "el sastre"
while True:
        print(" bienvenido a la libreria ")
        libro_valor = 25000

        eres_stud = input(" eres estudiante si/no :  ").lower()
        if eres_stud == "si":
                descuento = libro_valor * 0.85
        else:
                print(f" total a pagar ${libro_valor}")
                break
                
        cupon = input(" si tienes cupon ingresalo, si no tienes escribe no : ").upper()
        if cupon == "LIBRO10":
                descuento *= 0.90
        else:
                (" cupon invalido ")
        print(f" total  apagar es {descuento}") 
        break 
