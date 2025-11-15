# 1 panaderia de don pancho
while True:
    print ( " cada unidad de pan cuesta 300 $")
    pan = int(input(" ¿ Cuantos panes vas a comprar : ? "))
    precio = 300
    compra_total = pan * precio
    
    if pan > 20 :  
        descuento = compra_total * 0.10
        break
    elif pan > 50: 
        descuento = compra_total *0.20
        break
    elif pan <=20 :
        descuento = 0
        break
    elif pan <=0 :   
        print(" == !!cantidad invalida!! == ")
        
    else:
        print ( "vuelva a intentarlo ") 
         
total = compra_total - descuento
print(f"total : {total:,.0f} $") 