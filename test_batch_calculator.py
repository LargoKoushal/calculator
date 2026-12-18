from batch_calculator import process_calculation

def test_process_calculation():
    status, result, errorCode = process_calculation("add", "1", "2")
    assert status == "OK"
    assert result == 3
    assert errorCode == ""

def test_add_negative():
    status, result, errorCode = process_calculation("add", "5", "-2")
    assert status == "OK"
    assert result == 3
    assert errorCode == ""

def test_subtract_decimal():
    status, result, errorCode = process_calculation("subtract", "5.2", "2.5")
    assert status == "OK"
    assert result == 2.7
    assert errorCode == ""

def test_multiply_lead_whitespace():
    status, result, errorCode = process_calculation(" multiply", " 5", " 2")
    assert status == "OK"
    assert result == 10
    assert errorCode == ""

def test_divide_trail_whitespace():
    status, result, errorCode = process_calculation("divide ", "5 ", "2 ")
    assert status == "OK"
    assert result == 2.5
    assert errorCode == ""

def test_UNKNOWN_OPERATION():
    status, result, errorCode = process_calculation("*", "5", "2")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "UNKNOWN_OPERATION"

def test_INVALID_NUMBER():
    status, result, errorCode = process_calculation("subtract", "FIVE", "two")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "INVALID_NUMBER"

def test_DIVISION_BY_ZERO():
    status, result, errorCode = process_calculation("divide", "5.2", "0")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "DIVISION_BY_ZERO"

def test_error_code_priority_one():
    status, result, errorCode = process_calculation("/", "FIVE", "0")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "UNKNOWN_OPERATION"

def test_error_code_priority_two():
    status, result, errorCode = process_calculation("divide", "FIVE", "0")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "INVALID_NUMBER"


def test_error_code_priority_three():
    status, result, errorCode = process_calculation("*", "25", "0")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "UNKNOWN_OPERATION"

def test_whitespace_only_one():
    status, result, errorCode = process_calculation("add", "    ", " ")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "INVALID_NUMBER"

def test_whitespace_only_two():
    status, result, errorCode = process_calculation("   ", "1", "2")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "UNKNOWN_OPERATION"

def test_empty_inputs_one():
    status, result, errorCode = process_calculation("", "5", "2")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "UNKNOWN_OPERATION"

def test_empty_inputs_two():
    status, result, errorCode = process_calculation("multiply", "", "")
    assert status == "ERROR"
    assert result == ""
    assert errorCode == "INVALID_NUMBER"
