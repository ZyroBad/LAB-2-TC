from stack import Stack


CONCAT_OPERATOR = "CONCAT"
BINARY_OPERATORS = {"|", CONCAT_OPERATOR}
POSTFIX_OPERATORS = {"*", "+", "?"}
OPERATORS = BINARY_OPERATORS.union(POSTFIX_OPERATORS)
PRECEDENCE = {
    "|": 1,
    CONCAT_OPERATOR: 2,
    "*": 3,
    "+": 3,
    "?": 3,
}


class ShuntingYardError(ValueError):
    pass


def tokenize(expression):
    tokens = []
    index = 0

    while index < len(expression):
        symbol = expression[index]

        if symbol.isspace():
            index += 1
            continue

        if symbol == "\\":
            if index + 1 >= len(expression):
                raise ShuntingYardError("La expresion termina con un caracter de escape incompleto.")
            tokens.append(expression[index:index + 2])
            index += 2
            continue

        if symbol == "[":
            end_index = expression.find("]", index + 1)
            if end_index == -1:
                raise ShuntingYardError("Clase de caracteres sin cierre ']'.")
            tokens.append(expression[index:end_index + 1])
            index = end_index + 1
            continue

        if symbol == "{":
            end_index = expression.find("}", index + 1)
            if end_index == -1:
                raise ShuntingYardError("Cuantificador sin cierre '}'.")
            tokens.append(expression[index:end_index + 1])
            index = end_index + 1
            continue

        tokens.append(symbol)
        index += 1

    return tokens


def is_operand(token):
    return token not in OPERATORS and not is_quantifier(token) and token not in {"(", ")"}


def is_postfix_operator(token):
    return token in POSTFIX_OPERATORS or is_quantifier(token)


def is_quantifier(token):
    return token.startswith("{") and token.endswith("}")


def needs_concatenation(left_token, right_token):
    left_can_end_expression = is_operand(left_token) or left_token == ")" or is_postfix_operator(left_token)
    right_can_start_expression = is_operand(right_token) or right_token == "("
    return left_can_end_expression and right_can_start_expression


def add_explicit_concatenation(tokens):
    if not tokens:
        return []

    result = []

    for index, token in enumerate(tokens):
        if index > 0 and needs_concatenation(tokens[index - 1], token):
            result.append(CONCAT_OPERATOR)
        result.append(token)

    return result


def validate_token_order(tokens):
    previous_token = None
    expecting_operand = True

    for token in tokens:
        if is_operand(token):
            expecting_operand = False
        elif token == "(":
            expecting_operand = True
        elif token == ")":
            if expecting_operand:
                raise ShuntingYardError("Se encontro ')' sin una expresion valida antes.")
            expecting_operand = False
        elif is_postfix_operator(token):
            if expecting_operand or previous_token in BINARY_OPERATORS or previous_token == "(":
                raise ShuntingYardError(f"El operador '{token}' no tiene operando previo.")
            expecting_operand = False
        elif token in BINARY_OPERATORS:
            if expecting_operand:
                raise ShuntingYardError(f"El operador '{token}' no tiene operando izquierdo.")
            expecting_operand = True

        previous_token = token

    if expecting_operand and tokens:
        raise ShuntingYardError("La expresion termina con un operador incompleto.")


def infix_to_postfix(expression):
    raw_tokens = tokenize(expression)
    tokens = add_explicit_concatenation(raw_tokens)
    validate_token_order(tokens)

    output = []
    operators = Stack()
    steps = []

    for token in tokens:
        stack_before = operators.to_list()
        output_before = output.copy()

        if is_operand(token):
            output.append(token)
            action = f"Se agrega '{token}' a la salida."
        elif token == "(":
            operators.push(token)
            action = "Se inserta '(' en la pila de operadores."
        elif token == ")":
            while not operators.is_empty() and operators.peek() != "(":
                output.append(operators.pop())

            if operators.is_empty():
                raise ShuntingYardError("Parentesis de cierre sin apertura.")

            operators.pop()
            action = "Se desapilan operadores hasta encontrar '('."
        elif is_postfix_operator(token):
            output.append(token)
            action = f"Se agrega el operador postfix '{token}' a la salida."
        elif token in BINARY_OPERATORS:
            while (
                not operators.is_empty()
                and operators.peek() != "("
                and PRECEDENCE[operators.peek()] >= PRECEDENCE[token]
            ):
                output.append(operators.pop())

            operators.push(token)
            action = f"Se procesa el operador '{token}' segun su precedencia."

        steps.append(
            {
                "step": len(steps) + 1,
                "token": token,
                "stack_before": stack_before,
                "output_before": output_before,
                "action": action,
                "stack_after": operators.to_list(),
                "output_after": output.copy(),
            }
        )

    while not operators.is_empty():
        operator = operators.pop()
        if operator == "(":
            raise ShuntingYardError("Parentesis de apertura sin cierre.")
        output.append(operator)

        steps.append(
            {
                "step": len(steps) + 1,
                "token": operator,
                "stack_before": operators.to_list() + [operator],
                "output_before": output[:-1].copy(),
                "action": f"Se desapila '{operator}' al finalizar la expresion.",
                "stack_after": operators.to_list(),
                "output_after": output.copy(),
            }
        )

    return {
        "tokens": raw_tokens,
        "tokens_with_concat": tokens,
        "postfix": output,
        "steps": steps,
    }
