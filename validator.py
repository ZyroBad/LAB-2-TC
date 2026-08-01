from stack import Stack


OPENING_SYMBOLS = {"(", "[", "{"}
CLOSING_SYMBOLS = {")": "(", "]": "[", "}": "{"}


def validate_expression(expression: str):
    stack = Stack()
    steps = []
    error = None

    for index, symbol in enumerate(expression, start=1):
        stack_before = stack.to_list()

        if symbol in OPENING_SYMBOLS:
            stack.push(symbol)
            action = f"Se inserta '{symbol}' en la pila."
        elif symbol in CLOSING_SYMBOLS:
            if stack.is_empty():
                action = f"Se encontro '{symbol}' pero la pila estaba vacia."
                error = action
            else:
                top_symbol = stack.peek()
                expected_symbol = CLOSING_SYMBOLS[symbol]

                if top_symbol == expected_symbol:
                    stack.pop()
                    action = (
                        f"Se encontro '{symbol}' y coincide con '{top_symbol}'. "
                        "Se retira el simbolo superior de la pila."
                    )
                else:
                    action = (
                        f"Se encontro '{symbol}' pero el simbolo superior "
                        f"de la pila era '{top_symbol}'."
                    )
                    error = action
        else:
            action = "No es un simbolo de agrupacion. No modifica la pila."

        stack_after = stack.to_list()
        steps.append(
            {
                "step": len(steps) + 1,
                "position": index,
                "symbol": symbol,
                "stack_before": stack_before,
                "action": action,
                "stack_after": stack_after,
            }
        )

    final_stack = stack.to_list()

    if error is None and not stack.is_empty():
        error = "La expresion termino y quedaron simbolos abiertos en la pila."

    return {
        "balanced": error is None and stack.is_empty(),
        "steps": steps,
        "error": error,
        "final_stack": final_stack,
    }
