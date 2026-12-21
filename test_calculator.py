import pytest
from main import postfix, hishuv


@pytest.mark.parametrize("expression, expected", [
    ("2+3", 5),
    ("2+3*4", 14),
    ("(2+3)*4", 20),
    ("2^3", 8),
    ("10%3", 1),
    ("7$2", 7),
    ("4@2", 3),
    ("4&2", 2),
    ("3! ", 6),
    ("~3", -3),
    ("2+-2", 0),
    ("2+--3", 5),
    ("2*-(3+4)", -14),
    ("2--(3+4)", 9),
    ("2^3^2", 64),
    ("-2^2", -4),
    ("(-2)^2", 4),
])
def test_valid_expressions(expression, expected):
    result = hishuv(postfix(expression)).top()
    assert result == expected

@pytest.mark.parametrize("expression", [
    "",
    " ",
    "\t",
    "abc",
    "2a+3",
    "2**3",
    "2*^3",
    "2++3",
    "2-+3",
    "~~5",
    "()",
    "(2+3",
    "2+3)",
    "2 3",
    "2(3+4)",
    "(2)(3)",
    "5~",
    "!5",
    "2..5",
])
def test_invalid_expressions(expression):
    with pytest.raises(ValueError):
        postfix(expression)

@pytest.mark.parametrize("expression", [
    "2/0",
    "(-3)!",
    "(-1)^0.5",
    "0^-1",
])
def test_calculation_errors(expression):
    with pytest.raises(ValueError):
        hishuv(postfix(expression))

@pytest.mark.parametrize("expression, expected", [
    ("2+--(3+4)*2^2-6/3", 28),
    ("((2+3)*4)-(6/2)+5^2", 42),
])
def test_long_expressions(expression, expected):
    result = hishuv(postfix(expression)).top()
    assert result == expected

@pytest.mark.parametrize("expression, expected", [
    ("2+--3", 5),
    ("2+---3", -1),
    ("--2^2", 4),
    ("~(3+2)", -5),
    ("3!!", 720),
    ("((2+3)*(4+(2*3)))", 50),
    (" 2 + 3 * ( 4 - 1 ) ", 11),
])
def test_edge_cases(expression, expected):
    result = hishuv(postfix(expression)).top()
    assert result == expected