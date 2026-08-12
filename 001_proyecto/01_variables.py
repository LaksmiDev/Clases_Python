#Variables
#Una variable es como una caja con un nombre, donde guardas dato para utilizarlo despues
my_string_variable = "My String variable"
print(my_string_variable)

my_int_variable = 5
print(my_int_variable)

my_bool_variable = False
print(my_bool_variable)

my_int_to_str_variable = str(my_int_variable)
print(my_int_to_str_variable)
print (type(my_string_variable))

#Concatenación de variables en un print
print(my_string_variable, my_int_to_str_variable, my_bool_variable)
print("Este es el valor de:", my_bool_variable)

#Funciones del sistema
print(len(my_string_variable)) #len esta contando hasta los espacios

#Variable en una sola linea
name, surname, alias, age = 'Engel', 'Gabriela','EngelDev', 20
print("Me llamo:", name, surname, ". Mi edas es:",age, ". Y mi alias es:", alias)

#Inputs
#input es una entrada de datos que el usuario escribe mientras el programa esta funcionando
"""
name = input('cual es tu nombre?')
age = input ('cuantos años tienes?')
print(name)
print(age) 
"""

#cambiamos su tipo
name = 20
age = "Engel"
print(name)
print(age)

#Forzamos el tipo
address:str = "Mi dirección"
address= True
print(type(address))