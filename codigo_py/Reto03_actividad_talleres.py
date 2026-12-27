"""
Programa de terminal para gestionar las incripciones a talleres universitarios
"""
from pathlib import Path
import random

from faker import Faker
import pandas as pd
from rich.console import Console
from rich.prompt import Prompt, IntPrompt, Confirm
from rich.table import Table

console = Console()

COLUMNAS = ["id", "nombre", "email", "taller"]
TALLERES_VALIDOS = ["Python", "Robótica", "Impresión 3D"]

# Generar inscripciones ficticias en español y devuelve un DataFrame.
def generar_inscripciones(cantidad):
    fake = Faker("es_ES")
    registros = []
    for identificador in range(1, cantidad + 1):
        registros.append(
            {
                "id": identificador,
                "nombre": fake.name(),
                "email": fake.email(),
                "taller": random.choice(TALLERES_VALIDOS),
            }
        )
    return pd.DataFrame(registros, columns=COLUMNAS)

# Guardamos el DataFrame en CSV con codificación utf-8-sig y sin índice
RUTA_CSV = Path(__file__).resolve().parent / "datos_csv" / "talleres.csv"

def guardar_datos(datos, ruta):
    try:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        datos.to_csv(ruta, index=False, encoding="utf-8-sig")
        console.print(f"[bold green]Datos guardados en[/bold green]: {ruta}")
        return True
    except OSError as error:
        console.print(f"[bold red]Error al guardar el archivo en CSV[/bold red]: {error}")
        return False
# Cargar y validar el CSV si existe y devolver un DataFrame o None si falla
def cargar_datos(ruta):
    if not ruta.exists():
        return None
    try:
        datos = pd.read_csv(str(ruta), encoding="utf-8-sig")
        if list(datos.columns) != COLUMNAS:
            console.print("[bold red]El CSV no tiene las columnas esperadas[/bold red]")
            return None
        if not datos.empty:
            datos["id"] = datos["id"].astype(int)
            return datos
    except (OSError, pd.errors.EmptyDataError, pd.errors.ParserError, ValueError) as error:
        console.print(f"[bold red]Error al leer el archivo CSV[/bold red] {error}")
        return None

# Muestra las inscripciones en una tabla Rich o avisa si está vacía.
def mostrar_inscripciones (datos):
    if datos.empty:
        console.print("[bold yellow]No hay inscripciones registradas.[/bold yellow]")
        return

    tabla = Table(title="Inscripciones a talleres")
    tabla.add_column("ID", style="cyan", justify="center")
    tabla.add_column("Nombre", style="white")
    tabla.add_column("Email", style="green")
    tabla.add_column("Taller", style="magenta")

    for _, fila in datos.iterrows():
        tabla.add_row(
            str(fila["id"]),
            str(fila["nombre"]),
            str(fila["email"]),
            str(fila["taller"]),
        )
    console.print(tabla)
    console.print(f"Total de registros mostrados {len(datos)}")

# Devuelve un DataFame filtrado por taller sin modificar el original.
def filtrar_por_taller (datos, taller):
    if datos.empty:
        return datos.copy()
    return datos[datos["taller"] == taller].copy()

# Solicitamos nombre, correo y taller, se asigna ID y devuelve DataFrame actualizado.
def añadir_inscripciones(datos):
    while True:
        nombre = Prompt.ask("Introduce tu nombre y apellidos").strip()
        if nombre:
            break
        console.print("[bold red]El nombre no puede estar vacio.[/bold red]")
    while True:
        email = Prompt.ask("Introduce tu email").strip()
        if email:
            break
        console.print("[bold red]El email no puede estar vacio.[/bold red]")
    taller = Prompt.ask("Introduce el taller", choices=TALLERES_VALIDOS)

    nuevo_id = 1 if datos.empty else int(datos["id"].max()) + 1
    nueva_fila = pd.DataFrame(
    [
        {
            "id": nuevo_id,
            "nombre": nombre,
            "email": email,
            "taller": taller,
        }
    ]
)
    datos_actualizados = pd.concat([datos, nueva_fila], ignore_index=True)
    datos_actualizados["id"] = datos_actualizados["id"].astype(int)

    console.print(f"[bold green]Inscripcion añadida con ID {nuevo_id}.[/bold green]")
    return datos_actualizados

# Eliminamos la inscripción con el ID indicado sin renumerar los demás.
def eliminar_inscripcion (datos, identificador):
    if datos.empty or identificador not in datos["id"].values:
        console.print(f"[bold yellow]No existe ninguna inscripción con el ID {identificador}.[/bold yellow]")
        return datos.copy()

    datos_restantes = datos[datos["id"] != identificador].copy()
    console.print(f"[bold green]Inscripción con ID {identificador} eliminada.[/bold green]")
    return datos_restantes

# Mostramos menú con opciones y devuelve una opción entera válida.
def mostrar_menu():
    console.print("\n[bold cyan]––- Gestión de las inscripciones a talleres ---[/bold cyan]")
    console.print("1. Listar todas las inscripciones")
    console.print("2. Añadir una inscripción")
    console.print("3. Filtrar por taller")
    console.print("4. Dar de baja una inscripcion por ID")
    console.print("5. Guardar datos en CSV")
    console.print("6. Recuperar datos desde CSV")
    console.print("0. Salir")

    while True:
        opcion = IntPrompt.ask("Selecciona una opción")
        if opcion in (0, 1, 2, 3, 4, 5, 6):
            return opcion
        console.print("[bold red]Opción no válida. Introduce un número del 0 al 6.[/bold red]")

# Coordinar la carga incial, el menú y las operaciones sobre inscripciones.
def main():
    if RUTA_CSV.exists():
        datos_cargados = cargar_datos(RUTA_CSV)
        datos = datos_cargados if datos_cargados is not None else generar_inscripciones(5)
    else:
        datos = generar_inscripciones(5)
        guardar_datos(datos, RUTA_CSV)

    while True:
        opción = mostrar_menu()

        if opción == 1:
            mostrar_inscripciones(datos)
        elif opción == 2:
            datos = añadir_inscripciones(datos)
        elif opción == 3:
            taller = Prompt.ask("Taller", choices=TALLERES_VALIDOS)
            filtradas = filtrar_por_taller(datos, taller)
            mostrar_inscripciones(filtradas)
        elif opción == 4:
            identificador = IntPrompt.ask("Introduce el ID de la inscripción a dar de baja.")
            datos = eliminar_inscripcion(datos, identificador)
        elif opción == 5:
            guardar_datos(datos, RUTA_CSV)
        elif opción == 6:
            confirmar = Confirm.ask(
                "¿Recuperar datos desde el CSV? Se perderán los cambios no guardados en memoria."
            )
            if confirmar:
                datos_csv = cargar_datos(RUTA_CSV)
                if datos_csv is not None:
                    datos = datos_csv
                else:
                    console.print("[bold red]No se pudo recuperar el CSV. Se conservarán los datos actuales.[/bold red]")
            else:
                console.print("[bold yellow]Recuperar inscripción cancelada.Se conservan los datos actuales[/bold yellow]")
        elif opción == 0:
            guardar_al_salir = Confirm.ask("¿Deseas guardar los datos antes de salir?")
            if guardar_al_salir:
                if guardar_datos(datos, RUTA_CSV):
                    break
                console.print(
                    "[bold red]No se pudo guardar. Continúas en el programa para evitar perder datos.[/bold red]"
                )
            else:
                break

if __name__ == "__main__":
    main()