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

nombre = input('¿Como te llamas? ')
edad = input('¿Cuantos anos tienes? ')
direccion = input('¿Cuál es tu dirección? ')
telefono = input('¿Cuál es tu numero de teléfono? ')
clave = input('¿Cuál es tu numero de clave? ')
persona = {'nombre': nombre, 'edad': edad, 'direccion': direccion, 'telefono': telefono, 'clave': clave}
print(persona['nombre'], 'tiene', persona[ 'edad' ], 'anos, vive en', persona[ 'direccion'],'y su numero de telefono es', persona['telefono'] ,'Su clave es: ', persona['clave'])