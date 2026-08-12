##Diccionarios : es una estructura que guarda información en pares
#Clave: valor
my_dict = dict()
my_other_dict = {}

print(type(my_dict))
print(type(my_other_dict))

my_other_dict = {"Nombre": "Brais", "Apellido": "Moure", "Edad":35 , 1:"Python"}
my_dict = {
    "Nombre": "Brais",
    "Apellido":"Moure",
    "Edad": 35,
    "Lenguajes": {"Python", "Swift", "Kotlin"},
    1: 1.77
}

print(my_other_dict)
print(my_dict)

print(len(my_other_dict))

print(my_dict["Nombre"])

my_dict[ "Nombre"] = "Pedro"
print(my_dict[ "Nombre"])

print(my_dict[ 1])

my_dict[ "Calle"] = "calle Mouredev"
print(my_dict)

del my_dict[ "Calle"] #del sirve para eliminar
print(my_dict )

print("Moure" in my_dict)
print("Apellido" in my_dict)
print("Apellido" in my_dict)

#items: sirve para obtener clave y valor juntos
print(my_dict.items())
#keys sirve para obtener solo las claves de un diccionario
print(my_dict.keys())
#values: obtienes solo los valores
print(my_dict.values())

my_list = ["Nombre", 1, "Piso" ]

my_new_dict = my_other_dict.fromkeys(("Nombre", 1, "Piso"))
print(my_new_dict)

my_new_dict = dict.fromkeys(my_dict)
print(my_new_dict)

#Fromkeys sirve para crear un diccionario usando varias clvaes y asignándoles el mismo vlaor inicial
my_new_dict = dict.fromkeys(my_dict,["Brais", "Moure" ] )
print(my_new_dict)

my_values = my_new_dict

print(my_new_dict.values())
print(list(my_new_dict))
print(tuple(my_new_dict))
print(set(my_new_dict))




