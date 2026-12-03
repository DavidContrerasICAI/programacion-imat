import excepciones as ex
from constantes import *

def agregar_personas(diccionario:dict, nombre:str, edad:int)->int:
    diccionario[nombre] = edad
    return 1

def validar_numero(n1:str, n2:str):
    #if len(nombre) < 3:
    #    raise NombreError
    try:
        a = 1
        n1 = int(n1)
        a = 2
        n2 = int(n2)
        a = 3
    except ValueError as error:
        raise ex.NumeroError

    return a, n1, n2

def leer()->dict:
    """
    Lee las personas del fichero con la estrutura:
        nombre;edad;ciudad

    Args:
        - None
        
    Return:
        - dict: personas[nombre] = (ciudad, edad) 
    """
    f_out = open("data/errores.txt", "w")
    personas = {}
    try:
        nombre_fichero = "data/personas.csv"    # Se puede utilizar o el / o el \\
        with open(nombre_fichero, "r") as fichero:
            header = fichero.readline()
            for linea in fichero:
                try:
                    nombre, ciudad, edad = limpiar_campos(linea)
                    personas[nombre] = (ciudad, edad)
                except ex.EdadError as error:
                    print("Escribiendo a fichero de errores:", error)
                    f_out.write(linea)
                except ex.NombreError as error:
                    print(error)
    except FileNotFoundError as error:
        print(f"Fichero {nombre_fichero} encontrado")

    f_out.close()
    return personas

def sumar(a, b):
    return a + b

def limpiar_campos(linea:str)->tuple:
    """
    Limpia la línea del fichero de personas.

    Args:
        - línea de info de la persona
        "Luis Alberto;22;Madrid"

    Return:
        - Tupla con la info:   ("Luis Alberto", 22, "Madrid")

    Raises:
        - EdadError: cuando la edad está fuera de [0, 99]
        - NombreError: si nombre < 3 
    """
    linea = linea.strip()
    campos = linea.split(";")
    nombre, edad, ciudad = campos
    try:
        nombre = nombre.strip()
        if len(nombre) < NUMERO_MINIMO_LETRAS_NOMBRE:
            raise ex.NombreError(f"El nombre {nombre} debe tener al menos 3 carcateres")
        edad = int(edad.strip())
        if edad > EDAD_MIN and edad < EDAD_MAX:
            ciudad = ciudad.strip()  
        else:
            # FATAL: return "", "", 0
            raise ex.EdadError(f"La edad de {nombre} no está en el rango (0, 99)")
    except ValueError as error:   # Puedo omitirla, no es relevante
        # NO TIENE SENTIDO: print("Edad no válida.....")
        raise ex.EdadError(f"La edad de {nombre} no es un número")

    return nombre, ciudad, edad

def escribir(personas:dict)->None:
    with open("data\\personas.txt", "w") as fichero:    # Se puede utilizar o el / o el \\
        for nombre, valores in personas.items():
            ciudad, edad = valores
            fichero.write(f"{nombre}: {edad} vive en {ciudad}\n")
