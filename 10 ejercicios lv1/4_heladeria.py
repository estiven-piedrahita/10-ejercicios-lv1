# 4 heladeria "frosty" 

while True:
        chocolate = 4000
        vainilla = 3500
        topping = 1000
        print(" === sabores disponibles === ")
        print( "  helado de chocolate cuesta $4000  ")
        print(" helado de vainila cuesta $3500")
        print ( " los topping cuestan $1000")
        opcion = input ( " ¿ chocolate o vainilla :  ?" ).lower()
        if opcion == "chocolate":
                helado = 4000
        elif opcion == "vainilla":
                helado = 3500
        else: 
                 print( " dato incorrecto, vuelve a intentarlo ")
                
        quiere_topping = input(" desea agregarle topping, si/ no : ").lower()
        if quiere_topping == "si":
                total = helado + topping
        elif quiere_topping == "no" :
                total = helado
        else :
                print(" dato incorrecto escoje si/no ")
        print (f"  el precio del helado es {total}")
        break 