# Diccionario en python
# Jose Alvarez
# Diccionario en python
#Jose Alvarez
import pyfiglet
from rich.console import Console
# Inicializamos el objeto Console de rich
console = Console()
# Generamos el texto con arte ASCII usando pyfiglet
titulo = pyfiglet.figlet_format("JAAG")
console.print(titulo, style="bold cyan")
monedas = {"💳"'Euro': '€' , 'Dollar': '$', 'Yen':'¥', 'Quetzales': 'Q'}
moneda = input("Introduce una divisa: ")
print(monedas.get(moneda.title(),"La divisa no esta."))