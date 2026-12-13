# Librerias
from rich.console import Console
from rich.prompt import Prompt, IntPrompt, FloatPrompt, Confirm
from rich.table import Table
import numpy as np

# Listas de expedientes
expedientes_alumnos = []

# Bucle infinito pidiendo un expediente
while True:
    # Pedimos los datos del usuario
    nombre = Prompt.ask("Introduzca el nombre del alumno")
    edad = IntPrompt.ask("Introduzca la edad en años", default=18)
    calificacion_ciencias = FloatPrompt.ask("Introduzca la calificacion en el aerea"
                                            " cientifica [0-10]", default=5.0)
    calificacion_humanidades = FloatPrompt.ask("Introduzca la calificacion en el aerea"
                                            " humanidades [0-10]", default=5.0)
    calificacion_artistico = FloatPrompt.ask("Introduzca la calificacion en el aerea"
                                            " artistica [0-10]", default=5.0)

    # Generamos un diccionario
    expediente = {
        "nombre": nombre,
        "edad": edad,
        "calificacion_ciencias": calificacion_ciencias,
        "calificacion_humanidades": calificacion_humanidades,
        "calificacion_artistico": calificacion_artistico,
        "promedio": (calificacion_ciencias + calificacion_humanidades + calificacion_artistico)/3
    }

    # Añadimos a la lista
    expedientes_alumnos.append(expediente)

    # Solicitamos continuar
    continuar = Confirm.ask("¿Quieres registrar otro expediente?", default=True)
    if not continuar:
        break
# Imprimir una tabla del listado de los expedientes
console = Console()
# Se puede usar el formato: titulos_columnas = ["Nombre", "Edad",...] y usar un for
table = Table(show_header=True, header_style="bold green", title="Expedientes alumnos")
table.add_column("Nombre", justify="center")
table.add_column("Edad", justify="center")
table.add_column("Calificacion Ciencias", justify="center")
table.add_column("Calificacion Humanidades", justify="center")
table.add_column("Calificacion Artistico", justify="center")
table.add_column("Promedio", justify="center")
for expediente in expedientes_alumnos:
    table.add_row(expediente["nombre"],
                  str(expediente["edad"]),
                  str(expediente["calificacion_ciencias"]),
                  str(expediente["calificacion_humanidades"]),
                  str(expediente["calificacion_artistico"]),
                  str(round(expediente["promedio"],2)))
console.print(table)

# Guardamos los valores
valores_expedientes_alumnos = []
for expediente in expedientes_alumnos:
    valores_expedientes_alumnos.append([
        expediente["nombre"],
        expediente["edad"],
        round(expediente["calificacion_ciencias"],2),
        round(expediente["calificacion_humanidades"],2),
        round(expediente["calificacion_artistico"],2),
        round(expediente["promedio"],2)
    ])
datos_expedientes_alumnos = np.asarray(valores_expedientes_alumnos)
np.savetxt("expedientes_alumnos.csv",
           datos_expedientes_alumnos,
           delimiter=",",
           header="Nombre,Edad,Clf cientifica,Clf humanidade,Clf artistico,Promedio",
           fmt="%s",
           encoding="utf-8")