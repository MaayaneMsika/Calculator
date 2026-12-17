import math
from asyncio.windows_events import NULL


kdimuiot = {"+":1,
            "-":1,
            "*":2,
            "/":2,
            "^":3,
            "%":4,
            "$":5,
            "&":5,
            "@":5,
            "~":6,
            "!":6,
            "(":7,
            ")":7, }

binary = ["+", "-", "*", "/", "^", "%", "$", "&", "@"]
left_unari = ["~"]
right_unari = ["!"]

class Left_Unary:
    def __init__(self, op, left, right):
        self.left = left

class Right_Unary:
    def __init__(self, right):
        self.right = right



class Binary:
    def __init__(self, op, left, right):
        self.op = op
        self.left = left
        self.right = right


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def top(self):
        return self.items[-1]

    def size(self):
        return len(self.items)

    def is_empty(self):
        return self.items == []

    def __str__(self):
        return str(self.items)



def postfix(bitui):
    stack1_bitui = Stack()  # מחסנית הפלט
    stack2 = Stack()        # מחסנית האופרטורים

    num = ""

    for item in bitui:

        if item.isdigit() or item == ".":
            num += item

        else:
            if num != "":
                stack1_bitui.push(num)
                num = ""

            if item == " ":
                continue
            if item == "(":
                stack2.push(item)

            elif item == ")":
                while not stack2.is_empty() and stack2.top() != "(":
                    stack1_bitui.push(stack2.pop())

                if stack2.is_empty():
                    raise ValueError("Mismatched parentheses")

                stack2.pop()  # הוצאת הסוגר הפותח

            else:
                while (not stack2.is_empty()
                       and stack2.top() != "("
                       and kdimuiot[stack2.top()] >= kdimuiot[item]):

                    stack1_bitui.push(stack2.pop())

                stack2.push(item)

    if num != "":
        stack1_bitui.push(num)

    while not stack2.is_empty():
        if stack2.top() == "(":
            raise ValueError("Mismatched parentheses")

        stack1_bitui.push(stack2.pop())

    return stack1_bitui

def is_number(item):
    try:
        float(item)
        return True
    except (ValueError, TypeError):
        return False



def hishuv(stack1_bitui):
    stack2 = Stack()

    while not stack1_bitui.is_empty():

            if is_number(stack1_bitui.top()):
                if stack2.is_empty():
                    stack2.push(stack1_bitui.pop())
                else:
                    if is_number(stack2.top()):
                        result = calculate_binary_operation(stack1_bitui.pop(), stack2.pop(), stack2.pop())
                        stack1_bitui.push(result)
                    else:
                        stack2.push(stack1_bitui.pop())
            else:
                if stack1_bitui.top() in left_unari or stack1_bitui.top() in right_unari:
                    result = calculate_unary_operation(stack1_bitui.pop(), stack1_bitui.pop())
                    stack1_bitui.push(result)
                else:
                    stack2.push(stack1_bitui.pop())
    return stack2



def calculate_binary_operation(left, right, op):
    left = int(left)
    right = int(right)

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
    num = int(num)

    if op == "~":
        return -1 * num
    elif op == "!":
        return math.factorial(num)



trystack = Stack()
trystack = postfix("23+4*2!--1")
print(trystack)
print(hishuv(trystack))




