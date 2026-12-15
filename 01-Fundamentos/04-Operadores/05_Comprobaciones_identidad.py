"""
Ejemplos prácticos
1. Comprobaciones de identidad
    Crea dos variables, list1 y list2, donde:
      list1 hace referencia a una lista [1, 2, 3].
      list2 se asigna al mismo objeto.
    Usa el operador is para comprobar si list1 y list2 hacen referencia al mismo objeto.
    Usa el operador is not para comprobar si list1 y list2 hacen referencia a objetos diferentes.
    Imprime los resultados de las comprobaciones.
"""
# Variables
list1 = [1, 2, 3]
list2 = list1

#Comprobacion de identidad
print(list1 is list2)
print(list1 is not list2)
