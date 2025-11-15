#3 gimnasio solo leveling fit

nombre = input(" ingresa tu nomnbre : ")
print(f" hola, {nombre} te damos la bienvenida al gimnasio solo leveling fit \n ")
dias = int(input(" ¿cuantos dias entrenaste en la semana? "))
if dias >= 4 :
    print(" ¡excelente disciplina! ganas 1 punto de energia ")
elif dias == 2 or dias == 3:
    print(" bien pero puedes dar mas ")
elif dias == 0 or dias == 1:
    print (" no aflojes, tu puedes mejorar ")
else:
    print (" dato invalido ")