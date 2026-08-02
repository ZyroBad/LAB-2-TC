# Laboratorio 2 - Teoria de la Computacion

- David Sebastián Lemus Nitsch
- 241155

Cada problema se desarrolla en su propia branch para mantener separadas las soluciones y evitar mezclar archivos, requisitos o logica entre programas.

## Organizacion por branches

- `main`: informacion general del laboratorio.
- `problema-1`: solucion correspondiente al Problema 1.
- `problema-2`: programa que valida si expresiones regulares en infix estan balanceadas usando una pila.
- `problema-3`: programa que convierte expresiones regulares de infix a postfix usando Shunting Yard.

## Reglas de organizacion

- Cada problema debe estar solamente en su branch correspondiente.
- Los archivos de cada problema van directamente en la raiz de su branch.
- No se deben crear carpetas `problema-1`, `problema-2` o `problema-3` dentro de una misma branch.
- No se deben mezclar los programas de Problema 2 y Problema 3.
- Cada branch debe tener su propio `README.md` adaptado al contenido de esa branch.

## Resumen del Problema 2

El Problema 2 implementa un programa en Python que lee expresiones desde `input.txt` y verifica si los simbolos de agrupacion estan correctamente balanceados.

Simbolos validados:

- Parentesis: `( )`
- Corchetes: `[ ]`
- Llaves: `{ }`

La validacion usa explicitamente una pila implementada manualmente.

Branch correspondiente:

```bash
git switch problema-2
```

Ejecucion:

```bash
python main.py
```

## Resumen del Problema 3

El Problema 3 implementa el algoritmo Shunting Yard para convertir expresiones regulares escritas en infix a postfix.

El programa lee expresiones desde `input.txt`, procesa cada linea como una expresion independiente, muestra los pasos de conversion y guarda la salida en `output.txt`.

Branch correspondiente:

```bash
git switch problema-3
```

Ejecucion:

```bash
python main.py
```

## Video de demostracion

En esta seccion se debe agregar el enlace al video no listado de YouTube donde se muestran los dos programas funcionando:

- Problema 2: validacion de expresiones infix balanceadas mediante pila.
- Problema 3: conversion de expresiones regulares de infix a postfix mediante Shunting Yard.

Enlace del video:

https://youtu.be/HZya343Ws3E

## Estado de las branches

```text
main        -> informacion general del laboratorio
problema-1  -> solucion de conversion de expresiones regulares a AFD
problema-2  -> solucion del validador con pila
problema-3  -> solucion Shunting Yard infix a postfix
```
