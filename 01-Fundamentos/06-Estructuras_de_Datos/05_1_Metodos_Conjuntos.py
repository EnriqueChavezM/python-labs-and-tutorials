"""
Uso metodos de conjuntos
"""

print("Uso de métodos de conjuntos")
frutas = {"manzana", "banana", "naranja"}
union = {"1", "2", "3"}
print("Conjunto original:", frutas)  # Imprime {"manzana", "banana", "naranja"}

frutas.add("pera")
print("Conjunto después de add:", frutas)  # Imprime {"manzana", "banana", "naranja", "pera"}

frutas.remove("banana")
print("Conjunto después de remove:", frutas)  # Imprime {"manzana", "naranja", "pera"}

frutas.discard("uva")
print("Conjunto después de discard:", frutas)  # Imprime {"manzana", "naranja", "pera"}

frutas.pop()
print("Conjunto después de pop:", frutas)   #Elimina un elemento random

resultado = frutas.union(union)
print("Conjunto despues de union:", resultado)
frutas.clear()
print("Conjunto después de clear:", frutas)  # Imprime set()