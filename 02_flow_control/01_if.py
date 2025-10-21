#sentencias condicionales if, elif, else
#permiten ejecutar diferentes bloques de código según ciertas condiciones

import os
os.system('cls')


print("\n sentencia simple condicionak")



edad = 18

if edad >= 18:
    print("eres mayor de edad")
    print("puedes votar")






edad = 15

if edad >= 18:
    print("eres mayor de edad")
    print("puedes votar")

print("\n sentencia compuesta condicional con elif") 






edad = 15
if edad >= 18:
    print("eres mayor de edad")
else:
    print("eres menor de edad")







print("\n sentencia condicional con elif")
nota = 7
if nota >= 9:
    print("notable!")
elif nota >= 7:
    print("bien!")  
elif nota >= 5:
    print("suficiente")
else:   
    print("insuficiente")






print("\n condiciones multiples")

edad = 17
tiene_carne = False

if edad >= 18 and tiene_carne:
    print("puedes conducir")
else:
    print("no puedes conducir")



if edad >= 18 or tiene_carne:
    print("puedes conducir en la isla de margarita")
else:
    print("pagar al tombo")

es_fin_de_semana = False

if not es_fin_de_semana:
    print("a trabajar")



print("\n Anidar condicionales")
edad = 20
tiene_dinero = True

if edad >= 18:
  if tiene_dinero:
    print("Puedes ir a la discoteca")
  else:
    print("Quédate en casa")
else:
  print("No puedes entrar a la disco")

# Más fácil :
# if edad < 18:
#   print("No puedes entrar a la disco")
# elif tiene_dinero:
#   print("Puedes ir a la discoteca")
# else:
#   print("Quédate en casa")



numero = 5
if numero: # True
    print("El número no es cero")

numero = 0
if numero: # False
    print("El número no es cero")

nombre = ""
if nombre: 
    print("El nombre no está vacío")




numero = 3
es_el_tres = numero == 3

if es_el_tres:
    print("El número es tres")





print("\n La condicion ternaria")
# es una forma concisa de un if-else para asignar un valor a una variable

edad = 17 
mensaje = "Es mayor de edad" if edad >= 18 else "Es menor de edad"
print(mensaje)

###
# EJERCICIOS
###

# Ejercicio 1: Determinar el mayor de dos números
# Pide al usuario que introduzca dos números y muestra un mensaje
# indicando cuál es mayor o si son iguales

# Ejercicio 2: Calculadora simple
# Pide al usuario dos números y una operación (+, -, *, /)
# Realiza la operación y muestra el resultado (maneja la división entre zero)

# Ejercicio 3: Año bisiesto
# Pide al usuario que introduzca un año y determina si es bisiesto.
# Un año es bisiesto si es divisible por 4, excepto si es divisible por 100 pero no por 400.

# Ejercicio 4: Categorizar edades
# Pide al usuario que introduzca una edad y la clasifique en:
# - Bebé (0-2 años)
# - Niño (3-12 años)
# - Adolescente (13-17 años)
# - Adulto (18-64 años)
# - Adulto mayor (65 años o más)


   
