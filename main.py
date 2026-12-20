
from stack import Stack
from  hagdarot import kdimuiot, left_unari, right_unari, binary
from helping_func import is_number, calculate_unary_operation, calculate_binary_operation,tokenize, handle_unary_operator, is_unary_operator


def postfix(bitui):
    stack1_bitui = Stack()  # מחסנית הפלט
    stack2 = Stack()        # מחסנית האופרטורים

    tokens = normalize_minus(tokenize(bitui))

    expect_operand = True
    previous_token = None

    for i, item in enumerate(tokens):

        # מספר
        if is_number(item):
            if not expect_operand:
                raise ValueError("Invalid expression")

            stack1_bitui.push(item)
            expect_operand = False

        # מינוס
        elif item == "-":

            if not expect_operand:
                # מינוס בינארי
                operat = "-"

                while (not stack2.is_empty() and stack2.top() != "(" and kdimuiot[stack2.top()] >= kdimuiot[operat]):
                    stack1_bitui.push(stack2.pop())

                stack2.push(operat)
                expect_operand = True

            else:
                if (previous_token is None or previous_token == "("):
                    stack2.push("-u")

                elif i + 1 < len(tokens) and tokens[i + 1] == "(":
                    stack2.push("-u")

        # סוגר פותח
        elif item == "(":
            if not expect_operand:
                raise ValueError("Invalid expression")
            stack2.push(item)
            expect_operand = True

        # סוגר סוגר
        elif item == ")":
            if expect_operand:
                raise ValueError("Invalid expression")

            while not stack2.is_empty() and stack2.top() != "(":
                stack1_bitui.push(stack2.pop())

            if stack2.is_empty():
                raise ValueError("Mismatched parentheses")

            stack2.pop()

            if not stack2.is_empty() and (stack2.top() == "-u" or stack2.top() == "-s"):
                stack1_bitui.push(stack2.pop())

            expect_operand = False

        elif item == "-s":
            if not expect_operand:
                raise ValueError("Invalid expression")

            stack2.push("-s")
            expect_operand = True

        elif is_unary_operator(item):
            expect_operand = handle_unary_operator(item, stack2, expect_operand, stack1_bitui)

        # שאר האופרטורים
        elif item in binary:
            if expect_operand:
                raise ValueError("Invalid expression")

            operat = item

            while (not stack2.is_empty() and stack2.top() != "(" and kdimuiot[stack2.top()] >= kdimuiot[operat]):
                stack1_bitui.push(stack2.pop())

            stack2.push(operat)
            expect_operand = True

        else:
            raise ValueError("Invalid token")

        previous_token = item


    if expect_operand:
        raise ValueError("Invalid expression")

    while not stack2.is_empty():
        if stack2.top() == "(":
            raise ValueError("Mismatched parentheses")

        stack1_bitui.push(stack2.pop())

    return stack1_bitui



def hishuv(stack1_bitui):
    stack2 = Stack()

    while not stack1_bitui.is_empty():

        if is_number(stack1_bitui.top()):

            if stack2.is_empty():
                stack2.push(stack1_bitui.pop())

            else:
                if is_number(stack2.top()):
                    if stack2.size() < 2:
                        raise ValueError("Invalid expression")

                    result = calculate_binary_operation(
                        stack1_bitui.pop(),
                        stack2.pop(),
                        stack2.pop()
                    )
                    stack1_bitui.push(result)

                elif stack2.top() in left_unari or stack2.top() in right_unari:
                    result = calculate_unary_operation(
                        stack1_bitui.pop(),
                        stack2.pop()
                    )
                    stack1_bitui.push(result)

                else:
                    stack2.push(stack1_bitui.pop())

        else:
            stack2.push(stack1_bitui.pop())

    return stack2
def normalize_minus(tokens):
    new_tokens = []
    expect_operand = True
    tilde_waiting_for_operand = False

    for item in tokens:

        if item == "-":

            if not expect_operand:
                new_tokens.append("-")
                expect_operand = True

            else:
                previous_token = new_tokens[-1] if new_tokens else None

                if previous_token is None or previous_token == "(" or previous_token == "-u":
                    new_tokens.append("-u")

                elif previous_token in binary or previous_token == "-s" or previous_token == "~":
                    new_tokens.append("-s")

                else:
                    raise ValueError("Invalid expression")

        else:
            if item == "~":
                if tilde_waiting_for_operand:
                    raise ValueError("Invalid expression")

                if new_tokens and new_tokens[-1] == "-u":
                    raise ValueError("Invalid expression")

                tilde_waiting_for_operand = True

            elif is_number(item):
                tilde_waiting_for_operand = False

            elif item == "(":
                if tilde_waiting_for_operand:
                    tilde_waiting_for_operand = False

            new_tokens.append(item)

            if is_number(item) or item == ")" or item in right_unari:
                expect_operand = False

            elif item in binary or item == "(" or item in left_unari:
                expect_operand = True

    return new_tokens

#trystack = Stack()
#trystack = postfix("-4*-(2+8)+9+~2")
#print(trystack)
#print(hishuv(trystack))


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
        actual = float(result.top())

        if actual == expected:
            print(f"PASS: {expression} = {actual}")
            passed += 1
        else:
            print(f"FAIL: {expression}")
            print(f"Expected: {expected}, Got: {actual}")

    except (ValueError, ZeroDivisionError, OverflowError, IndexError) as e:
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
        print(f"ERROR: {expression} -> {type(e).__name__}: {e}")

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
            if float(result) == expected:
                print(f"PASS: {expression} = {result}")
                passed += 1
            else:
                print(f"FAIL: {expression} -> Expected {expected}, Got {result}")
        else:
            print(f"FAIL: {expression} -> Expected an exception, Got {result}")

    except ValueError as e:
        if expression == "0^0":
            print(f"FAIL: {expression} -> Unexpected ValueError: {e}")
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