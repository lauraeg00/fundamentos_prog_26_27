"""
Programa que calcula el descuento del precio de las entradas de cine preguntando edad y cantidad
"""

from rich.console import Console
from rich.table import Table

console = Console()

# Entrada de datos
edad = int(input("Introduce la edad: "))
numero_entradas = int(input("Introduce el numero de entradas: "))
presupuesto = float(input("Introduce el presupuesto disponible: "))

# Definicion de variables
precio_base = 8.0

# Clasificacion del descuento
if edad < 12:
    porcentaje_descuento = 50
elif edad >= 65:
    porcentaje_descuento = 25
else:
    porcentaje_descuento = 0

# Calculos aritmeticos
descuento_por_entrada = (precio_base * porcentaje_descuento) / 100
precio_por_entrada = precio_base - descuento_por_entrada
total = precio_por_entrada * numero_entradas

# Presentacion con Rich
console.print("[bold magenta]Resumen de la compra de entradas de cine[/bold magenta]")
tabla = Table()
tabla.add_column("Concepto", style="cyan")
tabla.add_column("Valor", justify="right")

tabla.add_row("Edad", str(edad))
tabla.add_row("Cantidad de entradas", str(numero_entradas))
tabla.add_row("Precio base", f"{precio_base:.2f} EUR")
tabla.add_row("Porcentaje de descuento", f"{porcentaje_descuento}%")
tabla.add_row("Descuento por entrada", f"{descuento_por_entrada:.2f} EUR")
tabla.add_row("Precio final por entrada", f"{precio_por_entrada:.2f} EUR")
tabla.add_row("Presupuesto", f"{presupuesto:.2f} EUR")
tabla.add_row("Total", f"{total:.2f} EUR")

console.print(tabla)

# Comparacion del presupuesto
if presupuesto >= total:
    sobra = presupuesto - total
    console.print(f"[bold green]Sobran {sobra:.2f} EUR[/bold green]")
else:
    falta = total - presupuesto
    console.print(f"[bold red]Faltan {falta:.2f} EUR[/bold red]")
