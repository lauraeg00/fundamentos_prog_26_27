# Importar la funcion print des de la libreria Rich
from rich import print, table
from rich.console import Console
from rich.table import Table

# Formateo de strings
print("[bold magenta]Buenos dias [/bold magenta] soy tu asistente personal")
print("[bold] Me llamo Laura [bold]")
Console().print("Introduce tu nombre: ", style = "underline magenta")

# Imprimir una tabla
tabla = Table(title="Lista de la compra")
tabla.add_column("Producto", style="cyan")
tabla.add_column("Cantidad", justify="right")
tabla.add_row ("Huevos","12")
tabla.add_row ("Patatas",str(2))
Console().print(tabla)

