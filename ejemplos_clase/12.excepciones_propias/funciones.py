import excepciones as ex

def leer()->dict:
    """
    Lee las personas del fichero con la estrutura:
        nombre;edad;ciudad

    Args:
        - None
        
    Return:
        - dict: personas[nombre] = (ciudad, edad) 
    """
    personas = {}
    try:
        nombre_fichero = "data/personas.csv"
        with open(nombre_fichero, "r") as fichero:
            header = fichero.readline()
            for linea in fichero:
                try:
                    nombre, ciudad, edad = limpiar_campos(linea)
                    personas[nombre] = (ciudad, edad)
                except ex.EdadError as error:
                    print(error)
                except ex.NombreError as error:
                    print("******Este error tiene otra gestión distinta")
                    print(error)
    except FileNotFoundError as error:
        print(f"Fichero {nombre_fichero} encontrado")
    return personas

def limpiar_campos(linea:str)->tuple:
    linea = linea.strip()
    campos = linea.split(";")
    nombre, edad, ciudad = campos
    try:
        nombre = nombre.strip()
        if len(nombre) < 3:
            raise ex.NombreError(f"El nombre {nombre} debe tener al menos 3 carcateres")
        edad = int(edad.strip())
        if edad > 0 and edad < 99:
            ciudad = ciudad.strip()  
        else:
            # FATAL: return "", "", 0
            raise ex.EdadError(f"La edad de {nombre} no está en el rango (0, 99)")
    except ValueError as error:   # Puedo omitirla, no es relevante
        # NO TIENE SENTIDO: print("Edad no válida.....")
        raise ex.EdadError(f"La edad de {nombre} no es un número")

    return nombre, ciudad, edad

def escribir(personas:dict)->None:
    with open("data\\personas.txt", "w") as fichero:
        for nombre, valores in personas.items():
            ciudad, edad = valores
            fichero.write(f"{nombre}: {edad} vive en {ciudad}\n")
