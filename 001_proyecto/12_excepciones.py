# Exception Handling

numberOne = 5
numberTwo = 1

# try - except
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")

except:
    # Se ejecuta si se produce una excepción
    print("Se ha producido un error")


# try - except - else - finally
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")

except:
    print("Se ha producido un error")

else:
    # Se ejecuta si NO se produce una excepción
    print("La ejecución continúa correctamente")

finally:
    # Se ejecuta siempre, haya error o no
    print("La ejecución continúa")


# Excepciones por tipo
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")

except ValueError:
    print("Se ha producido un ValueError")

except TypeError:
    print("Se ha producido un TypeError")

#captura de la información ded la excepción
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")

except ValueError as error:
    print(error)
except Exception as exception:
    print(exception)