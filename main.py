from validator import validate_expression


INPUT_FILE = "input.txt"
OUTPUT_FILE = "output.txt"
SEPARATOR = "=" * 60


def format_stack(stack_items):
    if not stack_items:
        return "[]"
    return "[" + ", ".join(stack_items) + "]"


def format_expression_result(expression_number, expression):
    result = validate_expression(expression)
    output_lines = [
        SEPARATOR,
        f"EXPRESION {expression_number}",
        f"Entrada: {expression}",
        "",
    ]

    if expression == "":
        output_lines.extend(
            [
                "La expresion esta vacia.",
                "No se realizaron operaciones sobre la pila.",
                "",
            ]
        )

    for step in result["steps"]:
        output_lines.extend(
            [
                f"Paso {step['step']}",
                f"Posicion: {step['position']}",
                f"Simbolo: {step['symbol']}",
                f"Pila antes: {format_stack(step['stack_before'])}",
                f"Accion: {step['action']}",
                f"Pila despues: {format_stack(step['stack_after'])}",
                "",
            ]
        )

    output_lines.append(f"Pila final: {format_stack(result['final_stack'])}")

    if result["balanced"]:
        output_lines.append("RESULTADO: EXPRESION BIEN BALANCEADA")
    else:
        output_lines.append("RESULTADO: EXPRESION NO BALANCEADA")
        output_lines.append(f"ERROR: {result['error']}")

    output_lines.append(SEPARATOR)
    output_lines.append("")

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
