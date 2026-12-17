from batch_calculator import process_calculation

def test_process_calculation():
    status, result, errorCode = process_calculation("add", "1", "2")
    assert status == "OK"
    assert result == 3
    assert errorCode == ""
