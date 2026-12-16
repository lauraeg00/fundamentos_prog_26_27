# Función y parámetros
def saludar():
    print("Hola, bienvenido a matrix")
def saludar_persona(nombre):
    print(f"Hola, {nombre} bienvenido a matrix")

def sumar(a,b):
    print(a+b)
def sumar_con_respuesta(a,b):
    return a+b
    # print(f"El resultado es {a,b}") es incorrecto.

def cuadrados(a):
    resultados = []
    resultados.append(a*a)
    resultados.append(a * a * a)
    return resultados

# Funciones dos parámetros donde importa el lugar
def mostrar_datos_alumno(nombre,edad,nacionalidad = "Española"):
    print(f"Nombre: {nombre}, Edad: {edad}, Nacionalidad: {nacionalidad}")

# Funcion paso por valor
def modificar_numero(numero):
    numero = numero * 2
    print(f"Numero modificado: {numero}")

# Ejemplo con una referencia (lista)
def modificar_lista(lista):
    lista.append(4)

# Uso de funciones
saludar()
saludar_persona("Laura")
sumar(5,6)
resultado=sumar_con_respuesta(6,5)
print(resultado)

resultado_cuadrados=cuadrados(6)
print(resultado_cuadrados)

# Uso de función con datos alumno
mostrar_datos_alumno(26,"Laura") #En este caso nos hemos equivocado
mostrar_datos_alumno(edad=26, nombre="Laura") #Corregimos el fallo, indicando que es cada cosa.
mostrar_datos_alumno("Lucia", 29, "Argentina") #Modificamos la nacionalidad.

# Uso paso por valor
altura=1.8
modificar_numero(altura)
print(altura)

# Uso por referencia
temperaturas = [2,6,29]
modificar_lista(temperaturas)
print(temperaturas)