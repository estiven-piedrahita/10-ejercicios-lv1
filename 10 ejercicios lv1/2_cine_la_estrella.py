# 2 cine "la estrella" 
while True:

    edad = int(input(" ingresa tu edad :  "))

    precio = 5000
    precio2 = 8000
    precio3 = 4000

    if edad <0:
        print(" solo datos positivos ")
        
    elif edad <=5 :
            print(" entrada gratis ")
    elif  edad <=11 :
        print(f" el precio de tu entrada es de {precio} ")
    elif  edad <= 59 :
            print(f" el precio de tu entrada es {precio2} ")
    elif edad >= 60:
            print( f" el precio de tu entrada es {precio3} con (descuento adulto mayor )" )
    else: 
            print(" dato invalida ") 
            
