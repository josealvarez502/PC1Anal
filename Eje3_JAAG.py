#Diccionario en python
#Jose Alvarez
import pyfiglet
from rich.console import Console
# Inicializamos el objeto Console de rich
console = Console()
# Generamos el texto con arte ASCII usando pyfiglet
titulo = pyfiglet.figlet_format("JAAG")
# Imprimimos el título en la consola con estilo
console.print(titulo, style="bold cyan")
frutas = {'Platano':1.35, 'Manzana' :0.8, 'Pera' :0.85, 'Naranja' :0.7}
fruta = input('¿Que fruta quieres? ').title()
kg = float(input('¿Cuantos kilos?'))
if fruta in frutas:
    print(kg, 'kilos de', fruta, 'valen Q.', frutas [fruta]*kg)
else:
   print("Lo siento, la fruta", fruta, "no esta disponible.")