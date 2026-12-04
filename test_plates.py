from plates import is_valid
def test_length():
    assert is_valid("H") == False
    assert is_valid("HELLO") == True
    assert is_valid("TOOLONG") == False
def test_start_letters():
    assert is_valid("CS50") == True
    assert is_valid("50CS") == False
def test_numbers_end():
    assert is_valid("CS05") == False
    assert is_valid("CS50P") == False
def test_punctuation():
    assert is_valid("PI3.14") == False
    assert is_valid("CS 50") == False
