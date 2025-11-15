# 6 parqueadero "rapidcar"
while True:
        
                
        multa_fija = 5000
        hora = 2000

        numer_horas = int(input(" cuantas horas utilizasste el parqueadero :  "))
        if numer_horas <0 :
                print(" solo numeros positivos ")
                continue
        elif numer_horas <=5 :
                total = hora * numer_horas
        elif numer_horas >5 :
                total = hora * numer_horas + multa_fija
        else:
                print(" digito invalido vuelve a intentarlo")

        print(f" el total a pagar es ${total} ")
        break 