# Diccionario en python
#Jose Alvarez
import pyfiglet
from rich.console import Console
# Inicializamos el objeto Console de rich
console = Console()
# Generamos el texto con arte ASCII usando pyfiglet
titulo = pyfiglet.figlet_format("JAAG")
# Imprimimos el título en la consola con estilo
console.print(titulo, style="bold cyan")
monedas = {"💳"'Euro': '€' , 'Dollar': '$', 'Yen':'¥', 'Quetzales': 'Q'}
moneda = input("Introduce una divisa")
if moneda.title() in monedas:
    print(monedas[moneda.title()])
else:
    print("LA DIVISA NO ESTA")