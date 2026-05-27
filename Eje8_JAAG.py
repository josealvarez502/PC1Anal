#Jose Alvarez
import pyfiglet
from rich.console import Console
# Inicializamos el objeto Console de rich
console = Console()
# Generamos el texto con arte ASCII usando pyfiglet
titulo = pyfiglet.figlet_format("JAAG")
# Imprimimos el título en la consola con estilo
console.print(titulo, style="bold cyan")

def registro_empleados():
    # Creamos un diccionario vacío para guardar los datos de los empleados
    empleados = {}

    # Solicitamos al usuario cuántos empleados desea registrar
    cantidad = int(input("¿Cuántos empleados desea registrar? "))

    # Iniciamos un bucle que se repetirá la cantidad de veces que indicó el usuario
    for i in range(cantidad):
        print(f"\nRegistro del empleado #{i + 1}")  # Mostramos el número del empleado
        # Solicitamos el nombre del empleado
        nombre = input("Ingrese el nombre del empleado: ")
        # Solicitamos el cargo que desempeña
        cargo = input("Ingrese el cargo del empleado: ")
        # Agregamos al diccionario usando el nombre como clave y el cargo como valor
        empleados[nombre] = cargo

    # Mostramos el listado completo de empleados con sus cargos
    print("\n ❎ Listado de Empleados Registrados:")
    for nombre, cargo in empleados.items():  # Recorremos cada par clave-valor del diccionario
        print(f"- {nombre}: {cargo}")  # Mostramos el nombre del empleado y su cargo


# Llamamos a la función para ejecutar el programa
registro_empleados()