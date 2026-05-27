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

curso = {'Matematicas': 6, 'Fisica' : 4, 'Quimica': 5, 'Analisis de Sistema': 10, 'Tecnologia': 10}
total_creditos = 0
for asignatura, creditos in curso.items():
  print(asignatura, 'tiene', creditos, 'créditos')
  total_creditos += creditos
print('Numero total de creditos del curso: ', total_creditos)