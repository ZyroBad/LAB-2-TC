# Laboratorio 2 - Problema 2

## Descripcion del problema

Este programa valida si expresiones regulares escritas en formato infix estan correctamente balanceadas. La validacion se limita a simbolos de agrupacion:

- Parentesis: `( )`
- Corchetes: `[ ]`
- Llaves: `{ }`

El programa no convierte expresiones a postfix ni implementa Shunting Yard. Esa funcionalidad corresponde al Problema 3, que debe desarrollarse en otra branch.

## Objetivo

Implementar un algoritmo que lea expresiones desde `input.txt`, procese cada linea de forma independiente y determine si sus simbolos de agrupacion estan balanceados usando explicitamente una pila.

## Expresion balanceada

Una expresion esta balanceada cuando:

- Cada simbolo de apertura tiene un simbolo de cierre correspondiente.
- Los simbolos se cierran en el orden correcto.
- No aparece un simbolo de cierre sin apertura previa.
- Al finalizar el recorrido, la pila queda vacia.

## Que es una pila

Una pila es una estructura de datos LIFO: el ultimo elemento en entrar es el primero en salir. En este problema, cada simbolo de apertura encontrado se inserta en la pila. Cuando aparece un simbolo de cierre, se revisa el simbolo superior para verificar si corresponde.

## Algoritmo

1. Leer cada expresion desde `input.txt`.
2. Crear una pila vacia para la expresion actual.
3. Recorrer la expresion caracter por caracter.
4. Si el caracter es `(`, `[` o `{`, insertarlo en la pila.
5. Si el caracter es `)`, `]` o `}`, verificar la pila.
6. Si la pila esta vacia, reportar cierre sin apertura.
7. Si la pila no esta vacia, comparar el cierre con el simbolo superior.
8. Si coinciden, retirar el simbolo superior.
9. Si no coinciden, reportar error de orden.
10. Ignorar los demas caracteres porque no modifican la pila.
11. Al terminar, la expresion es balanceada solo si no hubo errores y la pila esta vacia.

## Complejidad

- Tiempo: `O(n)` por expresion, donde `n` es la cantidad de caracteres.
- Espacio: `O(n)` en el peor caso, cuando todos los caracteres relevantes son simbolos de apertura.

## Estructura de archivos

```text
LAB-2-TC/
├── main.py
├── stack.py
├── validator.py
├── input.txt
├── output.txt
├── README.md
└── .gitignore
```

## Instrucciones de ejecucion

Ejecutar desde la raiz del repositorio:

```bash
python main.py
```

El programa lee `input.txt`, muestra el resultado en la terminal y guarda la misma salida en `output.txt`.

## Ejemplo de input.txt

```text
(a|b)*
([a-z]+)
{[()]}
([)]
(a|b
a|b)
```

## Ejemplo de salida

```text
============================================================
EXPRESION 1
Entrada: (a|b)*

Paso 1
Posicion: 1
Simbolo: (
Pila antes: []
Accion: Se inserta '(' en la pila.
Pila despues: [(]

RESULTADO: EXPRESION BIEN BALANCEADA
============================================================
```

## Demostracion de lectura dinamica

Para comprobar que el programa no tiene resultados codificados de forma fija, se puede modificar `input.txt`, agregar nuevas expresiones o cambiar las existentes y volver a ejecutar:

```bash
python main.py
```

La salida de `output.txt` cambiara segun el contenido actual de `input.txt`.

## Video de YouTube

Enlace del video no listado:

Pendiente de agregar.

## Aclaracion

Este repositorio en la branch `problema-2` contiene unicamente la solucion del Problema 2. El Problema 3, que consiste en implementar Shunting Yard para convertir expresiones regulares de infix a postfix, debe encontrarse en la branch `problema-3`.
