"""
Escribe una función llamada 'remove_duplicates' que tome una lista de números como argumento
 y devuelva una nueva lista sin duplicados, conservando el orden original de los elementos.

    Entrada de ejemplo:
        numbers = [1, 2, 2, 3, 4, 4, 5]
    Salida de ejemplo:
        [1, 2, 3, 4, 5]
    
Los números no siempre están ordenados. 
Cada número permanece donde aparece por primera vez: para [5, 2, 5, 9, 2], la función devuelve [5, 2, 9]. 
Un conjunto no conserva el orden, así que convertir la lista en un conjunto y volver a convertirla en una lista no es suficiente.

Usa un conjunto para recordar qué números ya has visto.

"""

def remove_duplicates(numbers):
    conjunto = set()
    lista = []
    for num in numbers:
        if num not in conjunto:
            conjunto.add(num)
            lista.append(num) 
    return lista

lista = input("Ingrese una lista de elementos separados por comas: ").split(",")
print(remove_duplicates(lista))