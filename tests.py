
from main import hishuv, postfix
from helping_func import tokenize, normalize_minus, sum_of_num

# עשיתי כמה טסטים - לא PYTEST

tests = {
    # בדיקות בסיסיות
    "2+3": 5,
    "2+3*4": 14,
    "(2+3)*4": 20,
    "2^3": 8,
    "10%3": 1,

    # בדיקות מינוס
    "2+-2": 0,
    "2+--3": 5,
    "2*-(3+4)": -14,
    "2--(3+4)": 9,
    "2---2!": 0,
    "2+---3": -1,
    "2*--(4+3)": 14,
    "2- - -3": -1,

    # בדיקות מינוס אונרי וחזקות
    "~3": -3,
    "~-3": 3,
    "~--3": -3,
    "~(2+3^2)": -11,
    "-2^2": -4,
    "-2^2+10": 6,
    "(-2)^2+3": 7,
    "2^3^2": 64,

    # בדיקות עצרת ואופרטורים משולבים
    "3!": 6,
    "~(3!)": -6,
    "3!+2^3*2": 22,
    "2*~(3+4)+5!": 106,

    # ביטויים מורכבים
    "2+--(3+4)*2^2-6/3": 28,
    "((2+3)*4)-(6/2)+5^2": 42,
    "10+2*(3+4)-(8%3)^2": 20,
    "2+(-2)^2*(3+1)": 18,
    "(12-4)*3+18/3-2^3": 22,
    "5*(2+3)^2-4!": 101,
    "~(2+3)*4+3!": -14,
    "(2+3)*(4+5)-6^2": 9,
    "3*(4+5)-2*(6-1)+7": 24,
    "((8+2)*3-(4^2))+5!/10": 26,

    # בדיקות מורכבות נוספות
    "((15-3)*2+8)/4+3^2": 17,
    "4*(6+2)-3!+10/2": 31,
    "(20-5)*2-(3^2+4!)/2": 13.5,
    "2*(3+4)^2-5!*2+100": -42,
    "((9+3)*2-5)*3+4^2": 73,
    "50/(2+3)+4*(6-2)-3!": 20,
    "~(3+4)*2+5!*2-10": 216,
    "3*(2+5)^2-(4!+6)/2": 132,
    "((18/3)+4)^2-5*(3+2)": 75,
    "2+3*4^2-5!/(2+3)": 26,
}

invalid_tests = [
    "+2",
    "2-+3",
    "2**3",
    "2^^3",
    "~~5",
    "2++3",
    "2^*3",
    "()",
    "(2+3",
    "2+3)",
    "2 3",
    "2(3+4)",
    "(2)(3)",
    "5~",
    "!5",
]

passed = 0

for expression, expected in tests.items():
    try:
        p = postfix(expression)
        result = hishuv(p)
        actual = result.top()

        if actual == expected:
            print(f"PASS: {expression} = {actual}")
            passed += 1
        else:
            print(f"FAIL: {expression}")
            print(f"Expected: {expected}, Got: {actual}")

    except (
        ValueError,
        ZeroDivisionError,
        OverflowError,
        IndexError
    ) as e:
        print(f"ERROR: {expression} -> {e}")

print(f"\nPassed: {passed}/{len(tests)}")
print("------------")

passed = 0

for expression in invalid_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"FAIL: {expression} -> {result}")

    except ValueError:
        print(f"PASS: {expression} -> ValueError")
        passed += 1

    except Exception as e:
        print(
            f"ERROR: {expression} -> "
            f"{type(e).__name__}: {e}"
        )

print(f"\nPassed: {passed}/{len(invalid_tests)}")
print("------------")

edge_tests = {
    "2/0": "Division by zero",
    "(-3)!": "Factorial requires a non-negative integer",
    "(-1)^0.5": "Result is not a real number",
    "0^0": 1
}

passed = 0

for expression, expected in edge_tests.items():
    try:
        result = hishuv(postfix(expression)).top()

        if expression == "0^0":
            if result == expected:
                print(f"PASS: {expression} = {result}")
                passed += 1
            else:
                print(
                    f"FAIL: {expression} -> "
                    f"Expected {expected}, Got {result}"
                )
        else:
            print(
                f"FAIL: {expression} -> "
                f"Expected an exception, Got {result}"
            )

    except ValueError as e:
        if expression == "0^0":
            print(
                f"FAIL: {expression} -> "
                f"Unexpected ValueError: {e}"
            )
        else:
            print(f"PASS: {expression} -> {e}")
            passed += 1

print(f"\nPassed: {passed}/4")

tokenize_tests = [
    ("12.5+3.5", ["12.5", "+", "3.5"]),
    (".5+5.", [".5", "+", "5."]),
    ("2 + 3 * 4", ["2", "+", "3", "*", "4"]),
    ("2--3", ["2", "-", "-", "3"]),
    ("(12+3)*2", ["(", "12", "+", "3", ")", "*", "2"]),
    ("2\t+\t3", ["2", "+", "3"]),
    ("100.25/0.5", ["100.25", "/", "0.5"]),
]

passed = 0

for expression, expected in tokenize_tests:
    result = tokenize(expression)

    if result == expected:
        print(f"PASS: {expression} -> {result}")
        passed += 1
    else:
        print(f"FAIL: {expression}")
        print(f"Expected: {expected}")
        print(f"Got:      {result}")

print(f"\nPassed: {passed}/{len(tokenize_tests)}")

print("------------")

invalid_expressions = [
    "2.3.4",
    "2..5",
    "2a+3",
    "2,5+3",
    "abc",
    "2&x",
]

for expression in invalid_expressions:
    try:
        result = postfix(expression)
        print(f"FAIL: {expression} -> {result}")
    except ValueError as e:
        print(f"PASS: {expression} -> {e}")

structural_tests = [
    "2+",
    "*2",
    "2*/3",
    "2^^3",
    "2++3",
    "(2+3))",
    "((2+3)",
    "2+()",
    "(+2)",
    "2+(-)",
    "2!3",
    "2//3",
]

passed = 0

for expression in structural_tests:
    try:
        result = postfix(expression)
        print(f"FAIL: {expression} -> {result}")
    except ValueError as e:
        print(f"PASS: {expression} -> {e}")
        passed += 1

print(f"\nPassed: {passed}/{len(structural_tests)}")
print("------------")

empty_tests = [
    "",
    " ",
    "     ",
    "\t",
    " \t  \t ",
]

for expression in empty_tests:
    try:
        result = postfix(expression)
        print(f"FAIL: {repr(expression)} -> {result}")
    except ValueError as e:
        print(f"PASS: {repr(expression)} -> {e}")

parentheses_tests = [
    "()",
    "(())",
    "((()))",
    "((2))",
    "(2+3)",
    "((2+3)*4)",
    "(2+())",
    "(()+2)",
    "((2+3)",
    "(2+3))",
]

passed = 0

for expression in parentheses_tests:
    try:
        result = postfix(expression)

        if expression in [
            "((2))",
            "(2+3)",
            "((2+3)*4)"
        ]:
            print(f"VALID: {expression} -> {result}")
        else:
            print(f"FAIL: {expression} -> {result}")

    except ValueError as e:
        if expression in [
            "()",
            "(())",
            "((()))",
            "(2+())",
            "(()+2)",
            "((2+3)",
            "(2+3))"
        ]:
            print(f"PASS: {expression} -> {e}")
            passed += 1
        else:
            print(f"FAIL: {expression} -> {e}")

print(f"\nInvalid expressions passed: {passed}/7")

more_invalid_tests = [
    "-~3",
    "--~--3",
    "~~3",
    "4~@3",
    "2--3!",
    "!~--3",
    "2+[3]",
]

passed = 0

for expression in more_invalid_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"FAIL: {expression} -> {result}")
    except ValueError as e:
        print(f"PASS: {expression} -> {e}")
        passed += 1

print(f"\nPassed: {passed}/{len(more_invalid_tests)}")

print(postfix("2--3!"))

unary_tests = [
    "~5",
    "5!",
    "~5!",
    "5!~",
    "~(3+2)!",
    "(3!)!",
]

for expression in unary_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"{expression} = {result}")
    except ValueError as e:
        print(f"{expression} -> Error: {e}")

complex_tests = [
    "-3!",
    "(-3)!",
    "--3!",
    "2*-(3!)",
    "~(2+3!)",
    "2+--(3+4)*2^2-6/3"
]

for expression in complex_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"{expression} = {result}")
    except ValueError as e:
        print(f"{expression} -> Error: {e}")

decimal_tests = [
    "2.5+3.5",
    ".5+1",
    "5.+2",
    "10.5/2",
    "2.5*4",
    "  2 + 3  ",
    "2.5+--3.5"
]

for expression in decimal_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"{expression} = {result}")
    except ValueError as e:
        print(f"{expression} -> Error: {e}")

print("-------")

decimal_tests = [
    "2.5+3.5",
    ".5+1",
    "5.+2",
    "10.5/2",
    "2.5*4",
    "  2 + 3  ",
    "2.5+--3.5"
]

for expression in decimal_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"{expression} = {result}")
    except ValueError as e:
        print(f"{expression} -> Error: {e}")

print("-------")

invalid_input_tests = [
    "2..5",
    "2.3.4",
    "2a+3",
    "2,5+3",
    "2 3",
    "()",
    "2+",
    "",
    "   ",
    "2(3)",
    "(2)(3)",
    "2+3)",
    "(2+3"
]

passed = 0

for expression in invalid_input_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"FAIL: {expression} -> {result}")
    except ValueError as e:
        print(f"PASS: {expression} -> {e}")
        passed += 1

print(f"\nPassed: {passed}/{len(invalid_input_tests)}")

tests = [
    ("~3", True),
    ("~-3", True),
    ("-~3", False),
]

for expression, should_work in tests:
    try:
        result = hishuv(postfix(expression))

        if should_work:
            print(f"PASS: {expression} -> {result}")
        else:
            print(
                f"FAIL: {expression} should be invalid, "
                f"but got {result}"
            )

    except ValueError as e:
        if not should_work:
            print(f"PASS: {expression} -> {e}")
        else:
            print(f"FAIL: {expression} -> {e}")

expressions = [
    "-3",
    "2-3",
    "2+-3",
    "2+--3",
    "2*-(3+4)",
    "2--(3+4)"
]

for expression in expressions:
    print(
        expression,
        "->",
        normalize_minus(tokenize(expression))
    )

sum_tests = {
    "123": 6,
    "456": 15,
    "1000": 1,
    "9": 9,
    "12.34": 10,
    "0": 0,
    "999.99": 45,
}

passed = 0

for num, expected in sum_tests.items():
    try:
        actual = sum_of_num(num)

        if actual == expected:
            print(f"PASS: {num} -> {actual}")
            passed += 1
        else:
            print(
                f"FAIL: {num} -> "
                f"Expected: {expected}, Got: {actual}"
            )

    except ValueError as e:
        print(f"ERROR: {num} -> {e}")

print(f"\nPassed: {passed}/{len(sum_tests)}")

invalid_hash_tests = [
    "#123",
    "12#3",
    "12+#",
    "##",
    "(12#",
    "12)#"
]

passed = 0

for expression in invalid_hash_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"FAIL: {expression} -> {result}")

    except ValueError as e:
        print(f"PASS: {expression} -> {e}")
        passed += 1

    except Exception as e:
        print(
            f"ERROR: {expression} -> "
            f"{type(e).__name__}: {e}"
        )

print(f"\nPassed: {passed}/{len(invalid_hash_tests)}")

special_tests = [
    "0^0",
    "0^1",
    "1^0",
    "0^-1",
    "(-1)^0.5",
    "(-2)^0.5",
    "2/0",
    "0/0",
    "(-3)!",
    "2.5!",
    "(-1)^2",
]

passed = 0

for expression in special_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"RESULT: {expression} = {result}")
        passed += 1

    except (ValueError, ZeroDivisionError, OverflowError) as e:
        print(f"ERROR: {expression} -> {e}")
        passed += 1

print(f"\nChecked: {passed}/{len(special_tests)}")

large_tests = [
    "2^10",
    "2^100",
    "2^1000",
    "2^10000",
    "2^100000",
    "10^1000",
    "999999^20",
    "1000000000*1000000000",
]

for expression in large_tests:
    try:
        result = hishuv(postfix(expression))
        print(f"SUCCESS: {expression}")
        print(
            f"Result length: "
            f"{len(str(result.top()))} characters"
        )

    except (ValueError, ZeroDivisionError, OverflowError) as e:
        print(f"ERROR: {expression} -> {e}")

division_tests = {
    "6/2": 3,
    "5/2": 2.5,
    "10/5": 2,
    "1/4": 0.25,
    "100000000000000000000/10": 10000000000000000000,
}

passed = 0

for expression, expected in division_tests.items():
    try:
        result = hishuv(postfix(expression))
        actual = result.top()

        if (
            actual == expected
            and type(actual) is type(expected)
        ):
            print(
                f"PASS: {expression} = {actual} "
                f"({type(actual).__name__})"
            )
            passed += 1
        else:
            print(
                f"FAIL: {expression} -> "
                f"Expected: {expected} "
                f"({type(expected).__name__}), "
                f"Got: {actual} ({type(actual).__name__})"
            )

    except (ValueError, ZeroDivisionError, OverflowError) as e:
        print(f"ERROR: {expression} -> {e}")

print(f"\nPassed: {passed}/{len(division_tests)}")

tests = {
    # ביטויים מורכבים תקינים
    "2+--(3+4)*2^2-6/3": 28,
    "((2+3)*4)-(6/2)+5^2": 42,
    "10+2*(3+4)-(8%3)^2": 20,
    "2+(-2)^2*(3+1)": 18,

    # שילוב אופרטורים
    "3!": 6,
    "3-~3": 6,
    "2+-2": 0,
    "2+--3": 5,
    "2*-(3+4)": -14,
    "2--(3+4)": 9,

    # קדימות וסדר פעולות
    "2^3^2": 64,
    "-2^2": -4,
    "(-2)^2": 4,
    "3!+2": 8,
    "3*2!": 6,
}

passed = 0

for expression, expected in tests.items():
    try:
        result = hishuv(postfix(expression)).top()

        if result == expected:
            print(f"PASS: {expression} = {result}")
            passed += 1
        else:
            print(f"FAIL: {expression}")
            print(f"Expected: {expected}, Got: {result}")

    except Exception as e:
        print(f"ERROR: {expression} -> {e}")

print(f"\nPassed: {passed}/{len(tests)}")

power_edge_tests = {
    "0^-1": "Cannot raise 0 to a negative power",
    "0^-2": "Cannot raise 0 to a negative power",
    "0^0": 1,
    "0^2": 0,
    "2^-1": 0.5,
    "2^-2": 0.25,
}

passed = 0

for expression, expected in power_edge_tests.items():
    try:
        result = hishuv(postfix(expression)).top()

        if isinstance(expected, str):
            print(
                f"FAIL: {expression} -> "
                f"Expected an error, got {result}"
            )
        elif result == expected:
            print(f"PASS: {expression} = {result}")
            passed += 1
        else:
            print(
                f"FAIL: {expression} -> "
                f"Expected {expected}, got {result}"
            )

    except ValueError as e:
        if isinstance(expected, str) and str(e) == expected:
            print(f"PASS: {expression} -> {e}")
            passed += 1
        else:
            print(
                f"FAIL: {expression} -> "
                f"Unexpected error: {e}"
            )

    except Exception as e:
        print(
            f"ERROR: {expression} -> "
            f"{type(e).__name__}: {e}"
        )

print(f"\nPassed: {passed}/{len(power_edge_tests)}")
