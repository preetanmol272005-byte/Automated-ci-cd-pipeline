from app.app import calculate_total, get_status
def test_calculate_total():
    assert calculate_total(100,3) == 300
def tests_get_status():
    assert get_status() == "application is running"