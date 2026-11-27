from bracket_checker import is_balanced


def test_valid_brackets():
    assert is_balanced("{[()]}")
    assert is_balanced("((()))")
    assert is_balanced("[]")


def test_invalid_brackets():
    assert is_balanced("([)]") == False
    assert is_balanced("{[(]}") == False
    assert is_balanced("(((") == False
    assert is_balanced("))") == False


def test_empty_expression():
    assert is_balanced("")