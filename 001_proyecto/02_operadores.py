#operadores
print (3 + 4) 
print(3 - 4)
print(3 * 4)
print(3 / 4)
print(10 % 2) #calcula el resto de la division
print(10 // 3) #una flor division, hagamos la division y de forma aproximada siempre un numero entero
print(2 ** 3) #calcular un exponente 

print("Hola " + "Python " + "Que tal?")
print("Hola " + str(5))
print("Hola " * (2**3)) #pone  a hola 6 veces

my_float = 2.5*2
print("Hola " * int(my_float)) #hace que "hola" se repita 5 veces

#operaciones comparativas
print(3>4)
print(3<4)
print(3>=4)
print(3<=4)
print(3==4) #3 es igual a 4? se usa para comparar
print( 3 != 4) #3 es diferente a 4
print(3>4 >2)

#len para contar caracteres
print(len("aaaaa") >= len("abaa")) #cuenta caracteres

#ordenación alfabetica
print("aaaaa">= "abaaaa")

###Operadores lógicos
print(3>4 and "Hola">"Python") #&&
print(3>4 or "Hola">"Python")
print(3<4 and "Hola"<"Python")
print(3<4 or "Hola">"Python")
print(3<4 or ("Hola">"Python" and 4==4))

print(not (3>4))