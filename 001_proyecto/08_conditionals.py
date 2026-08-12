#Conditionals: Sirven para que el programa tome decisiones segun se cumpla o no una conidción

my_condition = False

if my_condition:
    print("Se ejecuta la condicion del if")

my_condition = 5*3

if my_condition==10:
    print("Se ejecuta la conidcion del segundo if")

if my_condition>10 and my_condition <20:
    print("Es mayor que 10 y menor que 20")
elif my_condition ==1:
    print("Es igual a 1 ")
else:
    print("Es menor o igual que 10 o mayor o igual que 20")


print("La ejecucion continua")

my_string=""

if not my_string:
    print("My cadena de texto es vacia")

if my_string =="Mi cadena de textooooo":
    print("Estas cadenas de texto coinciden")