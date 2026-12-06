edad = int(input("Introduce tu edad: "))

# Preguntar sobre la edad
while False:
        edad = int(input("Introduce tu edad: "))
        if edad < 0:
            print("La edad no puede ser negativa")
            continue
        break
# print(f"Edad registrada: {edad}")

# Preguntar sobre la edad (Validar)
while True:
        edad = int(input("Introduce tu edad: "))
        if edad < 0:
            print("La edad no puede ser negativa")
            continue
        break
print(f"Edad registrada: {edad}")