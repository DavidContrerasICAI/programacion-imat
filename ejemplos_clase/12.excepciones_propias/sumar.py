import funciones as f
import sys
import excepciones as ex



print("**************", sys.argv)

try:
    numero = int("2a")
except ValueError as error:
    print("ERROR")

argumentos = sys.argv
if len(argumentos) == 4:
    _, n1, op, n2 = argumentos

    try:
        a, n1, n2 = f.validar_numero(n1, n2)

        if op == "+":
            resultado = n1 + n2
        elif op == "-":
                resultado = n1 - n2
        elif op == "/":
                resultado = n1 / n2
        elif op == "*":
                resultado = n1 * n2

        print(f"{n1} {op} {n2} = {resultado}")
    except ex.NumeroError as error:
        if a == 1:
            print("N1 no válido")
        elif a == 2:
            print("N2 no válido")

        print(f"N{a} no válido")
else:
    dic_personas = {"Luis": 22, "Ana": 33}

    if "Pepe" in dic_personas:
        print(dic_personas["Pepe"])

    claves:list[str] = dic_personas.keys()
    valores:list[int] = dic_personas.values()
    claves_valores:list[tuple] = dic_personas.items()

    dict_ciudades = {"balencia":"Valencia"}
    lista_ciudades_ok = ["Barcelona"]

    mi_lista = ["Barcelona", "balencia", "otra"]

    mi_nueva_lista = [] 
    i = 0
    for ciudad in mi_lista:
        if ciudad not in lista_ciudades_ok:
            if ciudad in dict_ciudades:
                mi_nueva_lista.append(dict_ciudades[ciudad])
        else:
            mi_nueva_lista.append(ciudad)    
        
        i += 1

    print(mi_nueva_lista)

    if "33" in claves:
        pass
    if 33 in valores:
        pass

    personas_nuevas = f.agregar_personas(dic_personas, "Javier", 40)
    print(dic_personas)