# Laboratorio 2 - Problema 3

## Descripcion del problema

Este programa convierte expresiones regulares escritas en formato infix a formato postfix usando el algoritmo Shunting Yard.

El programa corresponde unicamente al Problema 3. No incluye la solucion del Problema 1 ni el validador por pila del Problema 2 como programa separado.

## Objetivo

Leer expresiones desde `input.txt`, procesar cada linea como una expresion independiente y generar su equivalente postfix. La salida se muestra en la terminal y tambien se guarda en `output.txt`.

## Operadores soportados

- Union: `|`
- Concatenacion explicita interna: `CONCAT`
- Cerradura de Kleene: `*`
- Una o mas repeticiones: `+`
- Cero o una repeticion: `?`
- Cuantificadores: `{m,n}`
- Agrupacion: `( )`
- Clases de caracteres como operandos: `[a-z]`, `[AZ]`

## Precedencia

1. `*`, `+`, `?` y `{m,n}`
2. Concatenacion `CONCAT`
3. Union `|`

Los operadores postfix se agregan directamente a la salida porque aplican al operando anterior.

## Concatenacion explicita

Las expresiones regulares suelen escribir la concatenacion de forma implicita. Por ejemplo:

```text
ab
```

Internamente se procesa como:

```text
a CONCAT b
```

Esto permite aplicar Shunting Yard con una precedencia clara para la concatenacion.

## Algoritmo Shunting Yard

1. Leer una expresion desde `input.txt`.
2. Separarla en tokens.
3. Insertar concatenacion explicita cuando sea necesario.
4. Recorrer los tokens de izquierda a derecha.
5. Enviar operandos directamente a la salida.
6. Insertar `(` en la pila de operadores.
7. Al encontrar `)`, desapilar hasta encontrar `(`.
8. Para operadores binarios, desapilar operadores de mayor o igual precedencia.
9. Agregar operadores postfix directamente a la salida.
10. Al finalizar, desapilar los operadores restantes.

## Complejidad

- Tiempo: `O(n)` por expresion, donde `n` es la cantidad de tokens.
- Espacio: `O(n)` en el peor caso, por la pila de operadores y la salida.

## Estructura de archivos

```text
LAB-2-TC/
├── main.py
├── stack.py
├── shunting_yard.py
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

## Ejemplo de input.txt

```text
a(a|b)*b+a?
(a|b)*
ab
a(b|c)d
```

## Ejemplo de salida

```text
============================================================
EXPRESION 1
Infix: a|b

Tokens leidos: [a, |, b]
Tokens con concatenacion explicita: [a, |, b]

Postfix: a b |
RESULTADO: CONVERSION COMPLETADA
============================================================
```

## Demostracion de lectura dinamica

Para demostrar que el programa no tiene resultados codificados de forma fija, se puede editar `input.txt`, agregar expresiones nuevas y volver a ejecutar:

```bash
python main.py
```

El contenido de `output.txt` cambia segun las expresiones actuales del archivo de entrada.

## Video de YouTube

Enlace del video no listado:

Pendiente de agregar.

## Aclaracion sobre branches

Esta branch `problema-3` contiene solamente la solucion del Problema 3. El Problema 2 se encuentra en la branch `problema-2`.
