
# Las variables sirven para guardar datos en memoria.


my_name = "midudev"
print(my_name)  

age = 32
print(age)  

age = 39
print(age) 


name = "midudev"
print(type(name))  
name = 32
print(type(name))  


print(f"Hola {my_name}, tengo {age + 5} años")

# No recomendada forma de asignar variables
name, age, city = "midudev", 32, "Bogotá"


mi_nombre_de_variable = "ok" # snake_case
nombre = "ok"

miNombreDeVariable = "no-recomendado" # camelCase
MiNombreDeVariable = "no-recomendado" # PascalCase
minombredevariable = "no-recomendado" # todojunto

mi_nombre_de_variable_123 = "ok"

MI_CONSTANTE = 3.14 

# Nombres NO válidos de variables (esto generaría errores)
# 123123_variable = "ko"  # ❌ No puede comenzar con un número
# mi-variable = "ko"  # ❌ No puede contener guiones (-), usa guion bajo (_)
# mi variable = "ko"  # ❌ No puede contener espacios
# True = False  # ❌ No puedes sobrescribir palabras reservadas

# Palabras reservadas en Python (no se pueden usar como nombres de variables)

# ['False', 'None', 'True', 'and', 'as', 'assert',
# 'async', 'await', 'break', 'class', 'continue',
# 'def', 'del', 'elif', 'else', 'except', 'finally',
# 'for', 'from', 'global', 'if', 'import', 'in', 'is',
# 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise',
# 'return', 'try', 'while', 'with', 'yield']

# Anotaciones de tipo (opcional, para mayor claridad en el código)
is_user_logged_in: bool = True # Indica que la variable es un booleano
print(is_user_logged_in)

#name: str = "midudev" # Indica que la variable es una cadena de texto
print(name)