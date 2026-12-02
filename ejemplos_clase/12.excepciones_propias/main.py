import funciones as f
import sys

if __name__ == "__main__":
    argumentos = sys.argv

    personas:dict = f.leer()
    print(personas)

    if len(argumentos) == 1:
        nombre = input("Nombre: ")
    elif len(argumentos) == 2:
        nombre = argumentos[1]
        if nombre == "FILE":
            print("Buscando en fichero...")
            with open("data/nombre.txt", "r") as fichero_nombre:
                nombre = fichero_nombre.readline().strip()
    elif len(argumentos) == 3:
        nombre = argumentos[1] + " " + argumentos[2]
        #nombre = f"{argumentos[1]} {argumentos[2]}"

    if nombre in personas:
        print(personas[nombre])
    else:
        print("no hay ningún", nombre)
    f.escribir(personas)
