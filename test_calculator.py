
import pytest
from main import postfix, hishuv


# PYTEST
# ביטויים פשוטים ובדיקת מינוסים
@pytest.mark.parametrize("expression, expected", [
    ("2+3", 5),
    ("2.5-4.5", -2),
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


# ביטויים לא תקינים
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


# מקרי קצה וביטויים לא עובדים
@pytest.mark.parametrize("expression", [
    "2/0",
    "(-3)!",
    "(-1)^0.5",
    "0^-1",
    "--~--3",
    "3-{-3}",
    "4+[5]",
])
def test_calculation_errors(expression):
    with pytest.raises(ValueError):
        hishuv(postfix(expression))


# ביטויים מורכבים
@pytest.mark.parametrize("expression, expected", [
    ("2+--(3+4)*2^2-6/3", 28),
    ("((2+3)*4)-(6/2)+5^2", 42),
    ("10+2*(3+4)-(8%3)^2", 20),
    ("2+(-2)^2*(3+1)", 18),
    ("(12-4)*3+18/3-2^3", 22),
    ("5*(2+3)^2-4!", 101),
    ("~(2+3)*4+3!", -14),
    ("(2+3)*(4+5)-6^2", 9),
    ("3*(4+5)-2*(6-1)+7", 24),
    ("((8+2)*3-(4^2))+5!/10", 26),
    ("((15-3)*2+8)/4+3^2", 17),
    ("4*(6+2)-3!+10/2", 31),
    ("(20-5)*2-(3^2+4!)/2", 13.5),
    ("2*(3+4)^2-5!*2+100", -42),
    ("((9+3)*2-5)*3+4^2", 73),
    ("50/(2+3)+4*(6-2)-3!", 20),
    ("~(3+4)*2+5!*2-10", 216),
    ("3*(2+5)^2-(4!+6)/2", 132),
    ("((18/3)+4)^2-5*(3+2)", 75),
    ("2+3*4^2-5!/(2+3)", 26),
])
def test_long_expressions(expression, expected):
    result = hishuv(postfix(expression)).top()
    assert result == expected


# מקרי קצה נוספים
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
