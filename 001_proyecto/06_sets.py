#Sets: sirven para guardar varios elementos, pero NO permiten elementos repetidos

my_set = set()
my_other_set = {}

print(type(my_set))
print(type(my_other_set)) #inicialmente es un diccionario

my_other_set = {"Engel", "Gabriela", 20}
print(type(my_other_set))

print(len(my_other_set))



my_other_set.add("Gabriela")
print(my_other_set) #un set no es una estructura ordenada

my_other_set.add("Gabriela")
print(my_other_set)

print("Gabriela" in my_other_set)
print("Gabr" in my_other_set)

my_other_set.remove("Engel")
print(my_other_set)

my_other_set.clear()
print(len(my_other_set))

del my_other_set

my_set = {"Engel", "Gabriela", 20}
my_list = list(my_set)
print(my_list)
print(my_list[0])

my_other_set = {"kootlin", "Swift", "Python"}

my_new_set = my_set.union(my_other_set)
print(my_new_set.union(my_new_set).union(my_set).union({"JavaScript", "C#"}))

print(my_new_set.difference(my_set))