##loops: son bucles, sirven para repetir una acción varias veces sin escribir el mismo codigo una y otra vez
#iterar: intentar repetir algo

#WHILE: hay que pasarle una condición
#si la condicion nunca cambia seria infinito

my_condition = 0


while my_condition< 10:
    print(my_condition)
    my_condition += 2
else: #Es opcional
    print("Mi condicion es mayo o igual que 10")

print("la ejecución continua")

while my_condition <20:
    my_condition += 1 
    if my_condition ==15:
        print ("Se detiene la ejecución")
        #breka: sirve para salir de un lopp inmediatamente, aunq todavia quedaran repeticiones por hacer
        break
    print(my_condition)

    print("Mi condicion es menor que 20")

    #FOR
    my_list = [35, 24, 62, 52, 30, 30, 17]
    for element in my_list:
        print(element)


    my_tuple = (35, 1.77, "Engel", "Gabriela")
    for element in my_tuple:
        print(element)

    my_set = {"Engel", "Gabriela", 20}
    for element in my_set:
        print(element)
    
    my_dict = {"Nombre": "Brais", "Apellido": "Moure", "Edad":35 , 1:"Python"}
    for element in my_dict:
        print(element)
        if element =="Edad":
            continue
        print("Se eejecuta")
    else:
        print("El bucle for para diccionario ha finalizado")

