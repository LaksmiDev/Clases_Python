#tuplas: sirven para guardar varios elementos, parecida a unna lista
#pero normalmente no se pueden modificar despues de crearlas
my_tuple = tuple()
my_other_tuple = ()

my_tuple= (35, 1.77, "Engel", "Gabriela")
print(my_tuple)
print(type(my_tuple))

print(my_tuple[0])
print(my_tuple[-1])

print(my_tuple.count("Engel")) #sirve para saber cuantas veces aparece un elemento
print(my_tuple.index("Gabriela")) #index sirve para saber en que posicion esta un elemento
print(my_tuple.index("Engel"))

my_sum_tuple = my_tuple + my_other_tuple
print(my_sum_tuple)

print(my_sum_tuple[3:6])

my_tuple = list(my_tuple)
print(type(my_tuple))

my_tuple[3] = "Gabriela"
my_tuple.insert(1, "Azul")
my_tuple = tuple(my_tuple)
print(my_tuple)
print(type(my_tuple))


del my_tuple