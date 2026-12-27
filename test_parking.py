from parking import parking_fee, is_valid_code, RATE
def test_free_hours_189():
    assert parking_fee(0) == 0
    assert parking_fee(1) == 0
    assert parking_fee(2) == 0

def test_paid_hours_189():
    assert parking_fee(3) == RATE
    assert parking_fee(4) == RATE * 2

def test_daily_cap_189():
    assert parking_fee(6) == RATE * 4
    assert parking_fee(7) == RATE * 5
    assert parking_fee(8) == RATE * 5






def test_valid_code_189():
    assert is_valid_code("ABCDEFGHI") == True

def test_invalid_short_code_189():
    assert is_valid_code("ABCDEFGH") == False

def test_valid_long_code_189():
    assert is_valid_code("ABCDEFGHIJKLM") == True

def test_invalid_long_code_189():
    assert is_valid_code("ABCDEFGHIJKLMN") == False


def test_space_code_189():
    assert is_valid_code("ABCDE FGHI") == False