##Clases: la clase es un objeto que sirve para definir una entidad
class MyemptyPerson:
    pass

print(MyemptyPerson)
print(MyemptyPerson())

class Person:
    def _init_(self, name, surname):
        self.name = name
        self.surname = surname

my_person = Person("Brais" "Moure")
print(f"{my_person.name}{my_person.surname}")

