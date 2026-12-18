"""
Ejemplos prácticos
1. Comprobaciones de identidad
    Crea una función llamada 'compare_strings' que tome dos cadenas, 'str1' y 'str2', como argumentos. La función debe realizar las siguientes operaciones:
        - Comprobar si str1 es una subcadena de str2.
        - Comprobar si str2 empieza con str1. El método .startswith() hace esto: "hello world".startswith("hello") devuelve True.
        - Comprobar si str2 termina con str1. El método .endswith() hace esto: "hello world".endswith("world") devuelve True.
        - Comprobar si str1 y str2 son iguales (sin distinguir entre mayúsculas y minúsculas).
        - Devolver un diccionario que contenga los resultados de estas operaciones, con las claves "is_substring", "starts_with", "ends_with" y "is_equal".
"""
def compare_strings(str1, str2):
    
    dic = {}
    a1 = str1 in str2
    a2 = str2.startswith(str1)
    a3 = str2.endswith(str1)
    a4 = str1.lower() in str2.lower()
    dic["is_substring"] = a1
    dic["starts_with"] = a2
    dic["ends_with"] = a3
    dic["is_equal"] = a4
    return dic

    # Solucion de CODDY
    """
    def compare_strings(str1, str2):
    # Comprueba si str1 es una subcadena de str2
    is_substring = str1 in str2
    # Comprueba si str2 comienza con str1
    starts_with = str2.startswith(str1)
    # Comprueba si str2 termina con str1
    ends_with = str2.endswith(str1)
    # Comprueba si str1 y str2 son iguales (sin distinguir entre mayúsculas y minúsculas)
    is_equal = str1.lower() == str2.lower()
    # Devuelve un diccionario que contiene los resultados
    return {
        "is_substring": is_substring,
        "starts_with": starts_with,
        "ends_with": ends_with,
        "is_equal": is_equal
    }
    """   

tex2 = "HELLO"
tex1 = "hello"

print(compare_strings(tex1,tex2))
