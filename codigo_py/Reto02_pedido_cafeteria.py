"""
Programa para calcular el importe de un pedido
"""
from rich.console import Console
from rich.prompt import Prompt, IntPrompt
from rich.table import Table

console = Console()

# Creacion lista productos
productos = ["Cafe", "Bocadillo", "Zumo"]
precios = [1.50, 3.00, 2.00]
cantidades = []

# Solicitud nombre cliente
nombre_cliente = Prompt.ask("Introduce tu nombre")

# Recorremos posiciones de los productos
for i in range(len(productos)):
    console.print(f"{productos[i]} - {precios[i]:.2f} EUR")
    cantidad = IntPrompt.ask(f"¿Cuantas unidades de {productos[i]} quieres?")
    cantidades.append(cantidad)

# Calcular importe de cada producto y subtotal
subtotal = 0.0
importes = []

for i in range(len(productos)):
    importe_producto = precios[i] * cantidades[i]
    importes.append(importe_producto)
    subtotal += importe_producto

# Porcentaje de descuento
if subtotal >= 10:
    porcentaje_descuento = 10
else:
    porcentaje_descuento = 0

descuento = subtotal * porcentaje_descuento / 100
total = subtotal - descuento

# Presentacion con Rich
tabla = Table()
tabla.add_column("Producto")
tabla.add_column("Precio")
tabla.add_column("Cantidad")
tabla.add_column("Importe")

for i in range(len(productos)):
    tabla.add_row(
        productos[i],
        f"{precios[i]:.2f} EUR",
        str(cantidades[i]),
        f"{importes[i]:.2f} EUR",
    )

console.print(tabla)

# Resumen del pedido
console.print(f"Cliente: {nombre_cliente}")
console.print(f"Subtotal: {subtotal:.2f} EUR")
console.print(f"Porcentaje de descuento: {porcentaje_descuento} %")
console.print(f"Descuento: {descuento:.2f} EUR")
console.print(f"Total: {total:.2f} EUR")

# Mensajes segun el resultado

if subtotal == 0:
    console.print("[bold yellow]No se han seleccionado productos.[/bold yellow]")
elif porcentaje_descuento > 0:
    console.print("[bold green]Se ha aplicado el 10%.[/bold green]")
else:
    console.print("[bold blue]El descuento se aplica a partir de 10EUR.[/bold blue]")