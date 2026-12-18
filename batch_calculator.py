from math import isfinite

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation."""
    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide,
    }

    operation = operation.strip()

    if operation not in operations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    try:
        a = float(a_text.strip())
        b = float(b_text.strip())
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    if not isfinite(a) or not isfinite(b):
        return ("ERROR", "", "INVALID_NUMBER")

    if operation == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    result = operations[operation](a, b)
    return ("OK", result, "")