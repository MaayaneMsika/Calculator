
from stack import Stack
from hagdarot import kdimuiot, binary, left_unari, right_unari

def is_hisour_mius(stack_bitui):

    if stack_bitui.top() == '-' or stack_bitui.top() == '+':
        return True
    return False

def hisour_minus(stack_bitui):
    if stack_bitui.top() == '-':
        stack_bitui.pop()
        stack_bitui.push('+')
    else:
        stack_bitui.pop()
        stack_bitui.push('-')

def is_unary_minus(minus, stack_bitui):
    if stack_bitui.is_empty():
        return True
    if stack_bitui.top()  == "(":
        return True
    return False

#def unary_minus():

def is_signed_minus(stack_bitui):
    if stack_bitui.is_empty():
        return True
    elif stack_bitui.top() in binary:
        return True

    elif is_number(stack_bitui.top()):
        return True


    return False

def signed_minus(stack_bitui):
    num = float(stack_bitui.top())*-1
    return num



def is_number(item):
    try:
        num = float(item)
        return str(item).count(".") <= 1 and str(item) != "."
    except (ValueError, TypeError):
        return False


def calculate_binary_operation(left, right, op):
    left = float(left)
    right = float(right)

    if op == "+":
        return left + right
    elif op == "-":
        return left - right
    elif op == "*":
        return left * right
    elif op == "/":
        return left / right
    elif op == "^":
        result = pow(left, right)
        if isinstance(result, complex): #אם התוצאה היא מספר מורכב
            raise ValueError("Result is not a real number")
        return result
    elif op == "%":
        return left % right
    elif op == "$":
        return left if left>right else right
    elif op == "&":
        return left if left<right else right
    elif op == "@":
        return average(left, right)

def average(left, right):
    return (left + right)/2


def calculate_unary_operation( num, op):
    if op == "!":
        return factorial(num)

    num = float(num)

    if op == "~":
        return -num

    elif op == "-u":
        return -num

def factorial(num):
    num = float(num)

    if not num.is_integer() or num < 0:
        raise ValueError("Factorial requires a non-negative integer")

    num = int(num)
    result = 1

    for i in range(1, num + 1):
        result *= i

    return result

#def signed_minus():

#def unary_minus():

def classify_minus(previous_token, at_expression_start, minus_count):
    if at_expression_start:
        return "-u"

    elif previous_token in binary:
        return "-s" if minus_count % 2 != 0 else None

    else:
        return "-"

def count_consecutive_minuses(tokens, index):
    count = 0

    while index < len(tokens) and tokens[index] == "-":
        count += 1
        index += 1

    return count

def get_minus_sign(count):
    if count % 2 == 0:
        return 1
    return -1

def tokenize(bitui):
    tokens = []
    num = ""

    for item in bitui:
        if item.isdigit() or item == ".":
            num += item

        else:
            if num != "":
                tokens.append(num)
                num = ""

            if item == " " or item == "\t":
                continue

            tokens.append(item)

    if num != "":
        tokens.append(num)

    return tokens


def is_unary_operator(item):
    return item in left_unari or item in right_unari

def handle_unary_operator(item, stack2, expect_operand, stack1_bitui):

    # אסור שטילדה תופיע אחרי טילדה קודמת באותו רצף
    if item == "~" and not stack2.is_empty() and stack2.top() == "~":
        raise ValueError("Invalid expression")

    if item in left_unari:
        if not expect_operand:
            raise ValueError("Invalid expression")

        stack2.push(item)
        return True


    elif item in right_unari:

        if expect_operand:
            raise ValueError("Invalid expression")

        while (not stack2.is_empty()
               and stack2.top() in left_unari
               and kdimuiot[stack2.top()] >= kdimuiot[item]):
            stack1_bitui.push(stack2.pop())
        stack2.push(item)
        return False

