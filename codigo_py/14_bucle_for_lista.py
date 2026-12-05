# Lista de nombres
lista_alumnos = ["Ana", "Rocio", "Abraham", "Carlos"]

from rich import print
# Bucle sobre nombres_alumnos
for nombre in lista_alumnos:
    print(nombre.upper())

print(10*"-")

# Lista de numeros
numeros = [1, 2, 67, 4, 99, 6, 7, 8, 9, 10]
for numero in numeros:
    print(numero)

# Temperaturas
Temperaturas = [10, 20, 13, 4, 23, 6, -1, 8, 9, 10]
for Temperatura in Temperaturas:
    print(Temperatura)
    if Temperatura <= 0:
        print("[bold red]ERROR EN LA TEMPERATURA[/bold red]")
        break

# Ejemplo continue
numeros = [1, 2, 3, 4, -5, 56, 6, 7, 8,9, 9]
positivos=[]
for n in numeros:
    if n < 0:
        print("No es positivo")
        continue
    else:
      positivos.append(n)

print(positivos)