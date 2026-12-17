"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):

    if not operation:
        return ("ERROR", "", "UNKNOWN_OPERATION")
    
    op = operation.strip()

    if op not in {"add", "subtract", "multiply", "divide"}:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    if not a_text or not b_text:
        return ("ERROR", "", "INVALID_NUMBER")

    try:
        numA = float(a_text.strip())
        numB = float(b_text.strip())

    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    match op:
        case "add":
            return ("OK", add(numA, numB), "")
        case "subtract":
            return ("OK", subtract(numA, numB), "")
        case "multiply":
            return ("OK", multiply(numA, numB), "")
        case "divide":
            if numB != 0:
                return ("OK", divide(numA, numB), "")
            else:
                return ("ERROR", "", "DIVISION_BY_ZERO")
