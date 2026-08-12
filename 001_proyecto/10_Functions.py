##Funciones: son bloques de codigo que sirven para hacer una tarea especifica y poder reutilizarla varias vces sin repetir el mismo codigo

def my_function():
    print("Eso es una funcion")

my_function()
my_function()
my_function()

def sum_two_values (first_number, seocnd_number):
    print(first_number + seocnd_number)

sum_two_values(5,7)
sum_two_values("5", "7")
sum_two_values(1.4, 5.2)

def sum_two_values_with_return (first_value, second_value):
    my_sum = first_value * second_value
    print(my_sum)


my_result= sum_two_values(1.4, 5.2)
print(my_result)

my_result = sum_two_values_with_return (10,5)
print(my_result)

def print_name (name, surname):
    print(f"{name} {surname}")

print_name(surname ="Moure", name ="Brais")

def print_name_with_default (name, surname, alias = "Sin alias"):
    print(f"{name} {surname}{alias}")

print_name_with_default("Brais", "Moure")
print_name_with_default("Brais", "Moure", "MoureDev")

def print_texts(*text):
    for text in text:
        print(text)

print_texts("Hola", "Python", "Mouredev")
print_texts("Hola")