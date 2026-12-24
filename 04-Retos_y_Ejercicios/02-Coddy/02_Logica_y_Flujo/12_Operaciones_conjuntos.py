"""
Imagina que administras un club exclusivo cuyos miembros se dividen en distintos grupos según sus intereses. 
    
    Quieres averiguar:
        ¿Quiénes son los miembros que comparten un interés común en todos los grupos?
        ¿Quiénes son los miembros realmente únicos que pertenecen solo al primer grupo y no a ningún otro?

    Escribe un programa que:
        Reciba tres conjuntos, group1, group2 y group3, que representan a los miembros de tres grupos de interés.
        Encuentre la intersección de los tres grupos (los miembros comunes a todos los grupos) y la guarde en intersection_result.
        Encuentre la diferencia entre group1 y los otros dos grupos (los miembros que solo están en el primer grupo) y la guarde en difference_result.
        Las líneas debajo de tu código imprimen ambos resultados.

"""
grupo1 = eval(input())
grupo2 = eval(input())
grupo3 = eval(input())

intersection_result = grupo1.intersection(grupo2, grupo3)
difference_result = grupo1.difference(grupo2, grupo3)

print("Members in all groups:", sorted(list(intersection_result)))
print("Unique members in group1:", sorted(list(difference_result)))