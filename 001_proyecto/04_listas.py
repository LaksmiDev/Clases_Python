#Lista: sirve para guardar varios datos dentro de una variable 
#Se escribe entre corchetes
my_list = list()
my_other_list = [ ]
print(len(my_list))

my_list= [35, 24, 62, 30, 17 ]
print(my_list)
print(len(my_list))

my_other_list = [35, 1.77, "engel", "gabriela"]
print(type(my_other_list))

print(my_other_list[0]) #en listas se comienza desde 0
print(my_other_list[1])
print(my_other_list[-1])
print(my_other_list[-4]) #cuando es - inicias en el -1
print(my_other_list[3])
print(my_other_list.count(30)) #para contar cuantas veces esta

age,height, name, surname = my_other_list
print(name)

name, height, age, surname = my_other_list[2], my_other_list[1], my_other_list[0], my_other_list[3]
print(age)

print(my_list + my_other_list)
#print(my_list - my_other_list)
my_other_list.append("Gabriela")
print(my_other_list)

my_other_list.insert(1,"Rojo")
print(my_other_list)

my_other_list[1]= "Azul"
print(my_other_list)

my_other_list.remove("Azul")
print(my_other_list)

my_list.remove(30) #para eliminar un elemento de adentro
print(my_list)

print(my_list.pop())
print(my_list)

my_pop_element = my_list.pop(2)
print(my_pop_element)
print(my_list)



my_new_list = my_list.copy()
my_list.clear()
print(my_list)
print(my_new_list)

my_new_list.reverse()
print(my_new_list)

my_new_list.sort()
print(my_new_list)


my_list="Hola Python"
print(my_list)
print(type(my_list))

