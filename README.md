# Laboratorio 2 - Problema 1

## Descripcion

Esta branch contiene la solucion del Problema 1 del Laboratorio 2 de Teoria de la Computacion.

El objetivo del problema es convertir expresiones regulares a automatas finitos deterministas, mostrando el procedimiento completo:

- Conversion de expresion regular a AFN.
- Tabla de transiciones del AFN.
- Conversion de AFN a AFD.
- Tabla de transiciones del AFD.
- Diagrama del AFD resultante.

La solucion completa se encuentra en el documento PDF:

```text
Problema_1_lab_2_Sebastian_Lemus_TC.pdf
```

## Expresiones trabajadas

El documento desarrolla las siguientes expresiones regulares:

```text
(a) (a | t)c
(b) (a | b)*
(c) (a* | b*)*
(d) ((epsilon | a) | b*)*
(e) (a | b)* abb(a | b)*
(f) 0? (1?)? 0*
(g) if\([ae]+\)\{[ei]+\}(\n(else\{[jl]+}))?
(h) [ae03]+@[ae03]+.(com | net | org)(.(gt | cr | co))?
```

## Contenido del PDF

El PDF presenta el desarrollo manual del Problema 1. Para cada inciso se construye el automata usando el procedimiento visto en clase.

El documento incluye:

- Construcciones tipo Thompson para pasar de regex a AFN.
- Estados iniciales y finales de los AFN.
- Transiciones con simbolos y transiciones epsilon.
- Agrupacion de subconjuntos para construir el AFD.
- Estados equivalentes del AFD obtenidos por cerradura epsilon.
- Diagramas finales de los AFD.

## Procedimiento general

Para cada expresion regular se sigue este metodo:

1. Separar la expresion segun sus operadores principales.
2. Construir AFN pequenos para simbolos individuales.
3. Combinar los AFN usando union, concatenacion, cerradura de Kleene, operador opcional o repeticion positiva segun corresponda.
4. Registrar las transiciones del AFN, incluyendo transiciones epsilon.
5. Calcular la cerradura epsilon del estado inicial.
6. Aplicar construccion por subconjuntos para obtener los estados del AFD.
7. Marcar como finales los subconjuntos que contienen estados finales del AFN.
8. Dibujar el AFD resultante y construir su tabla de transiciones.

## Resumen por inciso

### Inciso (a)

Expresion:

```text
(a | t)c
```

Se construye un AFN para la union entre `a` y `t`, y luego se concatena con `c`. El AFD final reconoce cadenas de longitud 2 que empiezan con `a` o `t` y terminan con `c`.

### Inciso (b)

Expresion:

```text
(a | b)*
```

Se construye un AFN para la union `a | b` y se aplica cerradura de Kleene. El AFD reconoce cualquier cadena formada por cero o mas simbolos `a` o `b`.

### Inciso (c)

Expresion:

```text
(a* | b*)*
```

Se aplican cerraduras a `a` y `b`, luego una union, y finalmente otra cerradura. El AFD resultante acepta cadenas formadas por cualquier combinacion de `a` y `b`.

### Inciso (d)

Expresion:

```text
((epsilon | a) | b*)*
```

Se trabaja la union entre epsilon, `a` y `b*`, y luego se aplica cerradura de Kleene. El AFD acepta cadenas compuestas por simbolos `a` y `b`, incluyendo la cadena vacia.

### Inciso (e)

Expresion:

```text
(a | b)* abb(a | b)*
```

La expresion describe cadenas sobre `{a, b}` que contienen la subcadena `abb`. El AFD identifica el avance progresivo sobre el patron `a`, `ab` y `abb`.

### Inciso (f)

Expresion:

```text
0? (1?)? 0*
```

Se utilizan operadores opcionales y cerradura para aceptar cadenas con un posible `0`, un posible `1` y luego cero o mas `0`.

### Inciso (g)

Expresion:

```text
if\([ae]+\)\{[ei]+\}(\n(else\{[jl]+}))?
```

La expresion representa una estructura tipo `if`, con parentesis, llaves, una secuencia obligatoria de `a` o `e`, una secuencia obligatoria de `e` o `i`, y un bloque `else` opcional con simbolos `j` o `l`.

### Inciso (h)

Expresion:

```text
[ae03]+@[ae03]+.(com | net | org)(.(gt | cr | co))?
```

La expresion modela correos con caracteres permitidos antes y despues de `@`, un dominio principal `com`, `net` u `org`, y una extension regional opcional como `gt`, `cr` o `co`.

## Archivo incluido

```text
Problema_1_lab_2_Sebastian_Lemus_TC.pdf
```

Este archivo contiene la solucion manuscrita escaneada, con los automatas, tablas y conversiones correspondientes.

## Aclaracion sobre branches

Esta branch `problema-1` contiene unicamente la solucion del Problema 1. Los programas del Problema 2 y Problema 3 se encuentran en sus respectivas branches:

- `problema-2`
- `problema-3`
