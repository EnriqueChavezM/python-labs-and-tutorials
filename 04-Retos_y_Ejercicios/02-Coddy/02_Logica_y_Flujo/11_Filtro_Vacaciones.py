"""
Escribe un programa que compruebe si un paquete vacacional cumple los requisitos de un cliente.
Tu programa debe:
  Recibir las siguientes entradas:
    destination: El destino de las vacaciones (una cadena)
    price: El precio del paquete (un número de punto flotante)
    nights: Número de noches incluidas (un entero)
    family_preference: Si el cliente quiere que sea adecuado para familias (un booleano)
    package_family_friendly: Si el paquete es adecuado para familias (un booleano)
  Evaluar si el paquete es adecuado según estas condiciones:
    El destino debe ser "Hawaii" o "Bahamas"
    El precio debe ser inferior a $2000
    El paquete debe incluir al menos 4 noches
    La adecuación para familias debe coincidir con la preferencia del cliente: el paquete es adecuado tanto si ambos son True o ambos son False, siempre que sean iguales
  Imprimir el resultado:
    "Package is suitable" si se cumplen todas las condiciones
    "Package is not suitable" si no se cumple alguna condición
  Nota: Para las entradas booleanas, introduce 1 para True y 0 para False.
"""
# Obtener las entradas del usuario
destination = input()
price = float(input())
nights = int(input())
family_preference = bool(int(input()))     # 1 para True, 0 para False
package_family_friendly = bool(int(input()))  # 1 para True, 0 para False

# Check if the package is suitable
destino = ["Hawaii" ,"Bahamas"]
# Condición 1: Verificar el destino
if (destination in destino):
    # Condición 2: Verificar el precio y las noches
    if (price <= 2000 and nights >= 4 ):
        # Condición 3: Verificar la preferencia de amigabilidad familiar
        if (family_preference == package_family_friendly):
            print("Package is suitable")
        else:
            print("Package is not suitable")
    else:
        print("Package is not suitable")
else:
    print("Package is not suitable")
