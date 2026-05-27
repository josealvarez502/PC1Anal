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

persona = {}
continuar = True
while continuar:
   clave = input(' ¿Que dato quieres introducir? ')
   valor = input(clave + ': ')
   persona [clave] = valor
   print(persona)
   continuar = input('¿Quieres añadir mas información (Si/No)? ') =="Si"