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

carrito_compra = {}
continuar = True
while continuar:
   item = input('Introduce un articulo: ')
   precio = float(input('Introduce el precio de ' + item + ': '))
   carrito_compra[item] = precio
   continuar = input('¿Quieres añadir articulos a la lista (Si/No)? ') == "Si"
coste = 0
print('Lista de la compra')
for item, precio in carrito_compra.items():
  print(item, '\t', precio)
  coste += precio
print('Coste total: ', coste)