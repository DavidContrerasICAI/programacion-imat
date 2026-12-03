import funciones as f
import excepciones as ex
print(abs(-1)==1)

print(f.sumar(2, 3)==5)

try:
    f.limpiar_campos("Luis Alberto;22a;Madrid")
    print("Algo ha ido mal. Debería haber lanzado un error") 
except ex.EdadError as error:
    print("OK")    # Si la función limpiar campos lanza un EdadError, todo ha ido bien.