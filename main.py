from shunting_yard import ShuntingYardError, infix_to_postfix


INPUT_FILE = "input.txt"
OUTPUT_FILE = "output.txt"
SEPARATOR = "=" * 60


def format_list(items):
    if not items:
        return "[]"
    return "[" + ", ".join(items) + "]"


def format_expression_result(expression_number, expression):
    output_lines = [
        SEPARATOR,
        f"EXPRESION {expression_number}",
        f"Infix: {expression}",
        "",
    ]

    if expression == "":
        output_lines.extend(
            [
                "La expresion esta vacia.",
                "RESULTADO: ERROR",
                "ERROR: No se puede convertir una expresion vacia.",
                SEPARATOR,
                "",
            ]
        )
        return "\n".join(output_lines)

    try:
        result = infix_to_postfix(expression)
    except ShuntingYardError as error:
        output_lines.extend(
            [
                "RESULTADO: ERROR",
                f"ERROR: {error}",
                SEPARATOR,
                "",
            ]
        )
        return "\n".join(output_lines)

    output_lines.extend(
        [
            f"Tokens leidos: {format_list(result['tokens'])}",
            f"Tokens con concatenacion explicita: {format_list(result['tokens_with_concat'])}",
            "",
        ]
    )

    for step in result["steps"]:
        output_lines.extend(
            [
                f"Paso {step['step']}",
                f"Token: {step['token']}",
                f"Pila antes: {format_list(step['stack_before'])}",
                f"Salida antes: {format_list(step['output_before'])}",
                f"Accion: {step['action']}",
                f"Pila despues: {format_list(step['stack_after'])}",
                f"Salida despues: {format_list(step['output_after'])}",
                "",
            ]
        )

    output_lines.extend(
        [
            f"Postfix: {' '.join(result['postfix'])}",
            "RESULTADO: CONVERSION COMPLETADA",
            SEPARATOR,
            "",
        ]
    )

    return "\n".join(output_lines)


def read_expressions(file_path):
    with open(file_path, "r", encoding="utf-8") as input_file:
        return [line.rstrip("\n") for line in input_file]


def write_output(file_path, content):
    with open(file_path, "w", encoding="utf-8") as output_file:
        output_file.write(content)


def main():
    try:
        expressions = read_expressions(INPUT_FILE)
    except FileNotFoundError:
        message = f"Error: no se encontro el archivo {INPUT_FILE}."
        print(message)
        write_output(OUTPUT_FILE, message + "\n")
        return
    except OSError as error:
        message = f"Error al leer {INPUT_FILE}: {error}"
        print(message)
        write_output(OUTPUT_FILE, message + "\n")
        return

    results = []

    for expression_number, expression in enumerate(expressions, start=1):
        results.append(format_expression_result(expression_number, expression))

    output = "\n".join(results)
    print(output, end="")
    write_output(OUTPUT_FILE, output)


if __name__ == "__main__":
    main()
