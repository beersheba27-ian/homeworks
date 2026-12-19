import re

def validate_expr(expr:str)->tuple[str, list[str], list[str]]|None:
    """
    'expr' - string with arithmetic Python expression (no function calls inside an expression)
    may contain - operands, operators, parrentheses, spaces
    operands - either number ( like 10, -20, 10.2, -25.4, etc.)
      or Python name (like count, flag, mode123, etc. )
    returns - if expression is a valid one, tuple with following:
    - an initial expression but with neither spaces nor parrenthesses
    - list of operands in the expression order (before getting operands spaces and parrentheses should be removed)
    - list of operators in the expression order (the first and the las elements are empty strings)
    Validation should be performed in two steps:
    1. By iterating all characters of an input string there should be validated 
    balancing of the parrentheses, each opened parrenthesis '(' should have the closed on ')'
    2. Validating expression against regex taking into consideration the following
     - only allowed operands (number  or Python name)
     - only allowed operators (+,-,*,/, //, **, %)
     - open parrenthesses may reside only before operand
     - close parrenthesses may reside only after operand
     - sign '-' should be linked part of operand with no a space
     - an operator may reside only between two operands
    """
    result = None
    if (
        _parentheses_are_balanced(expr)
        and re.fullmatch(_expression_pattern(), expr) is not None
    ):
        normalized_expr = re.sub(r"[\s()]", "", expr)
        result = _parse_normalized_expr(normalized_expr)
    return result


def _parse_normalized_expr(
    normalized_expr: str,
) -> tuple[str, list[str], list[str]] | None:
    operand_pattern_negative = rf"-(?:{_number_pattern()}|{_name_pattern()})"
    operand_pattern_positive = operand_pattern_negative[1:]
    operand_pattern = rf"(?:(?<=//)|(?<=\*\*)|(?<=[+\-*/%])){operand_pattern_negative}|(?:^{operand_pattern_negative})|{operand_pattern_positive}"
    
    operand_re = re.compile(operand_pattern)
    operator_re = re.compile(_operator_pattern())
    operands: list[str] = []
    operators: list[str] = [""]

    expr = normalized_expr
    operands = re.findall(operand_re, expr)

    expr = re.sub(operand_re, "", expr)
    operators += re.findall(operator_re, expr)
    operators += [""]

    return (normalized_expr, operands, operators)

def _number_pattern() -> str:
    return r"\d+(?:\.\d+)?"


def _name_pattern() -> str:
    return r"[^\W\d]\w*"


def _operand_pattern() -> str:
    return rf"-?(?:{_number_pattern()}|{_name_pattern()})"


def _operator_pattern() -> str:
    return r"//|\*\*|[+\-*/%]"


def _expression_pattern() -> str:
    operand = _operand_pattern()
    operator = _operator_pattern()
    term = rf"\(*\s*{operand}\s*\)*"
    return rf"\s*{term}(?:\s*(?:{operator})\s*{term})*\s*"


def _parentheses_are_balanced(expr: str) -> bool:
    balance = 0
    for character in expr:
        if character == "(":
            balance += 1
        elif character == ")":
            balance -= 1
            if balance < 0:
                return False
    return balance == 0