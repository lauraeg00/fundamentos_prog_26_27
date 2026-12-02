# Print
print ("Hola laura")

# Variables str
comilla_simple = 'Hola Laura'
comilla_doble = "Hola mundo"
comilla_triple = """Esto es un texto largo de varias lineas (2)
de una misma cadena de texto"""
print (comilla_triple)

# Concatenacion
# nombre = "Laura"
nombre = input("Por favor escribe tu nombre:").strip().upper()
print ("Por favor dame tus apellidos:")
apellidos = input().strip().upper()
#apellidos = "Egea i Grueso"
nombre_completo = nombre + " " + apellidos
print (nombre_completo)

# Formateo v1
edad = 27
edad_srt =str(edad)
conectar_str_num = nombre_completo + " " + str(edad)
mensaje = "Hola mi nombre es {} y tengo {} años".format(nombre_completo, edad)
print(conectar_str_num)
print (mensaje)

# Formateo f-string
mensaje_f_string = f"Hola, mi nombre es {nombre_completo} y tengo {edad} años"
print (mensaje_f_string)
