# 4. Operadores

---

## Tabla de Contenido

- [4. Operadores](#4-operadores)
  - [Tabla de Contenido](#tabla-de-contenido)
  - [Aritméticos](#aritméticos)
    - [Aritméticos de Asignación](#aritméticos-de-asignación)
  - [Lógicos](#lógicos)
    - [Leyes de De Morgan](#leyes-de-de-morgan)
  - [Relacionales](#relacionales)
  - [Pertenencia *in*](#pertenencia-in)
    - [Usos de pertenencia](#usos-de-pertenencia)
  - [Ejemplo Practico](#ejemplo-practico)

---

## Aritméticos

Los operadores son símbolos especiales que representan cálculos simples, como la suma y la multiplicación.

| Símbolo | Descripción | Descripción | Ejemplo |
| :---: | :---: | :--- | :---: |
| + | Suma | Agrega dos números | V = 4.5 + 3 = 7.5 |
| - | Resta | Resta el segundo al primer número | V = 4.5 – 3 = 1.5 |
| * | Multiplicación | Multiplica dos números | V = 5 * 3 = 15 |
| / | División | Divide el primer número entre el segundo y da decimales | V = 5 / 2 = 2.5 |
| // | División Entera | Divide y deja solo la parte entera, borrando los decimales | V = 5 / 2 = 2 |
| % | Modulo | Da el residuo o resto de una división | V = 7 % 3 = 1 |
| ** | Potencia | Eleva el número a la potencia | V = 2 ** 3 = 8 |

### Aritméticos de Asignación

Los operadores de asignación son aquellos que se utilizan para asignar un valor a una variable.

| Operador | Ejemplo | Equivalencia |
| :---: | :---: | :---: |
| = | X = 2 | X = 2 |
| += | X += 2 | X = X + 2 |
| -= | X -= 2 | X = X - 2 |
| *= | X *= 2 | X = X * 2 |
| /= | X /= 2 | X = X / 2 |
| //= | X //= 2 | X = X // 2 |
| %= | X %= 2 | X = X % 2 |
| **= | X **= 2 | X = X ** 2 |

---

## Lógicos

Los operadores lógicos nos permiten trabajar con valores de tipo booleano. Se utilizan para combinar expresiones y evaluar múltiples condiciones

| Símbolo | Descripción |
| :---: | :--- |
| ``and`` | Es una “y” lógica que devuelve un resultado *True* solo si todos sus operadores son *True* |
| ``or`` | Es una “o” lógica que devuelve un resultado *True* solo si alguno sus operadores son *True* |
| ``not`` | Es una negación que devuelve un resultado *True* si su argumento es *False* |

### Leyes de De Morgan

1. **Primera Ley:** Negar una expresión con *and* equivale a negar cada parte por separado y cambiar el *and* por un *or*.
  **Ejemplo:** `not (A and B) = (not A) or (not B)`

2. **Segunda Ley:** Negar una expresión con *or* equivale a negar cada parte por separado y cambiar el *or* por un *and*.
  **Ejemplo:** `not (A or B) = (not A) and (not B)`

---

## Relacionales

Los operadores relacionales se utilizan para comparar dos valores, que pueden ser números, caracteres, cadenas de caracteres, constantes o variables.

| Símbolo | Descripción | Ejemplo | Resultado |
| :---: | :---: | :---: | :---: |
| == | Igual que | X = (‘a’ == ‘b’) | X = False |
| != | Distinto que | X = (‘a’ != ‘b’) | X = True |
| < | Menor que | X = (1 < 10) | X = True |
| > | Mayor que | X = (11 > 22) | X = False |
| <= | Menor o igual que | X = (12 <= 15) | X = True |
| >= | Mayor o igual que | X = (12 >= 15) | X = False |

---

## Operador Ternario

El operador ternario es una forma concisa de escribir sentencias `if-else` simples en una sola línea.

***Sintaxis***

```python
valor_if_true if condición else valor_if_false
```

Así es como funciona:

- Si la condition es **verdadera**, la expresión se evalúa como valor_if_true.
- Si la condition es **falsa**, la expresión se evalúa como valor_if_false.

El operador ternario es particularmente útil para *asignaciones condicionales simples* donde se desea elegir entre dos valores basándose en una condición.
También puedes usar el operador ternario directamente dentro de una llamada a `print()`, sin asignar primero el resultado a una variable

---

## Comprobaciones de pertenencia

El operador de pertenencia ``in`` se utiliza para verificar si un elemento o subcadena se encuentra dentro de una colección o secuencia (como listas, tuplas, cadenas de texto, diccionarios o conjuntos).

Devuelve un valor booleano: *True* si el elemento está presente y *False* si no lo está. Su operador opuesto es ``not in``.

***Sintaxis***

```python
elemento in secuencia
elemento not in secuencia
```

### Usos de pertenencia
<!-- markdownlint-disable MD033 -->
| **Uso** | **Contexto/Sintaxis** | **Descripción** |
| :---: | :---: | :--- |
| Secuencias*(Listas y Tuplas)* | `elemento in secuencia` | Comprueba si el elemento se encuentra dentro de una lista o tupla. |
| Cadenas de texto *(Strings)* | ``subcadena in cadena`` | Verifica si un fragmento de texto o carácter forma parte de una cadena más larga. |
| Diccionarios *(Claves)* | <ul><li>`clave in diccionario`</li><li>`clave in diccionario.key()`</li></ul> | Comprueba de forma predeterminada si una clave existe en el diccionario **(no busca en los valores).** |
| Conjuntos *(Sets)* | ``elemento in conjunto`` | Realiza una búsqueda de pertenencia optimizada con un rendimiento muy eficiente **($O(1)$ en promedio).** |
| Bucles for *(Iteración)* | ``for variable in iterable`` | Define la secuencia sobre la cual el bucle va a iterar elemento por elemento. |
| Comprensiones *(List, Set, Dict)* | ``[x for x in iterable]`` | Se utiliza dentro de las comprensiones para extraer y procesar elementos de un iterable. |
<!-- markdownlint-enable MD033 -->
---

## Comprobaciones de identidad

Los operadores `is` e `is not` comprueban la identidad del objeto en la memoria, no solo la igualdad de valores como `==`.

- Uso de `is` para comprobar si las variables se refieren al mismo objeto:

  ```python
  a = [1, 2, 3]
  b = a
  c = [1, 2, 3]
  print(a is b)  # Salida: True
  print(a is c)  # Salida: False
  ```
  
- Uso de `is not` para comprobar si las variables se refieren a objetos diferentes:

  ```python
  x = 5
  y = 5
  z = 10
  print(x is not y)  # Salida: False
  print(x is not z)  # Salida: True
  ```
  
> [!NOTE]
> Las comprobaciones de identidad determinan si dos variables apuntan al mismo objeto en la memoria, no solo si tienen el mismo valor.

---

## Ejemplo Practico

1. [Ejemplo Operadores](/01-Fundamentos/04-Operadores/02_Ejemplo_Operadores.py)
2. [Operador Ternario](/01-Fundamentos/04-Operadores/03_Operador_Ternario.py)
3. [Comprobaciones de pertenencia](/01-Fundamentos/04-Operadores/04_Operador_Pertenencia.py)
4. [Comprobaciones de identidad](/01-Fundamentos/04-Operadores/05_Comprobaciones_identidad.py)

---

[Inicio](#4-operadores)

---

[Tabla de contenido principal](/Tabla_Contenido.md)

---
