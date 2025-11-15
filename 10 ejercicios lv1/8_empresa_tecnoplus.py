#8 empresa " tecnoPlus"

nota_logica = float(input( "ingresa tu nota logica :  "))
nota_tecnica = float (input("ingresa tu nota tecnica : "))

if 0.0<= nota_tecnica<=5.0 and 0.0 <= nota_logica <= 5.0:
    nota_final = (nota_logica * 0.7) + (nota_logica * 0.3)
    print(f"nota final : {nota_final:.2f}")
    
if nota_final>= 3:
        print(" aprobado ")
elif 2<= nota_final <3:
        print("revision ")
else:
        print( " reprobado") 