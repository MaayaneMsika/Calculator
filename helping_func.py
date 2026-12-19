import math

from stack import Stack
from hagdarot import kdimuiot, binary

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
        float(item)
        return True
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
        return left ** right
    elif op == "%":
        return left % right
    elif op == "&":
        return max(left, right)
    elif op == "@":
        return min(left, right)


def calculate_unary_operation(op, num):
    num = float(num)

    if op == "~":
        return -1 * num
    elif op == "!":
        return math.factorial(num)
    elif op == "-u":
        return num*-1


#def signed_minus():

#def unary_minus():

def classify_minus(previous_token, at_expression_start):
    if at_expression_start:
        return "-u"

    elif previous_token in binary:
        return "-s"

    else:
        return "-"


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