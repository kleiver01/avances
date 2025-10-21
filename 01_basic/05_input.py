#Pedir informacion al usuario

print("hola, como te llamas\n")

nombre = input()

print(f"hola {nombre}, encantado de conocerte\n")

age = int(input("cuantos años tienes?\n"))

print(f"Dentro de 20 años tendras {age + 20} años")

print("Para obtener multiples valores")
country, city = input("Escribe tu pais y ciudad donde vives \n").split()

print(f"Vives en {country}, {city}")