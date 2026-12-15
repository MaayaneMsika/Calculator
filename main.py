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
    #postfix_str = NULL
    stack1_bitui = Stack()
    stack2 = Stack()

    num = ""
    for item in bitui:
        if item == "(":
            stack1_bitui.push(item)
        else:
            if item.isdigit() or item == ".":
                num += item
            else:
                if num != "":
                    stack1_bitui.push(num)
                    num = ""
                if stack2.is_empty():
                    stack2.push(item)
                else:
                    if kdimuiot[item] > kdimuiot[stack2.top()]:
                        if item == ")":
                            stack2.push(item)
                            while stack1_bitui.top() != "(":
                                stack2.push(stack1_bitui.pop())
                            stack1_bitui.pop()
                            while stack2.top() != ")":
                                stack1_bitui.push((stack2.top()))
                            stack2.pop()
                            stack1_bitui.push(stack2.pop())
                        else:
                            stack2.push(item)

                    else:
                        stack1_bitui.push(stack2.pop())
                        stack2.push(item)

    if num != "":
        stack2.push(num)
    while not stack2.is_empty():
        stack1_bitui.push(stack2.pop())

   # postfix_str  =NULL
    #while not stack1_bitui.is_empty():
       # postfix_str += stack1_bitui.pop()

    return stack1_bitui #postfix_str


def hishuv(stack1_bitui):
    stack2 = Stack()

    while not stack1_bitui.is_empty():
        if stack2.is_empty():
            stack2.push(stack1_bitui.pop())
        else:
            if stack1_bitui.top().isdigit():
                if stack2.top().isdigit():
                    result = calculate_binary_operation(stack1_bitui.pop(), stack2.pop(), stack2.pop())
                    stack1_bitui.push(result)
                else:
                    stack2.push(stack1_bitui.pop())
            else:
                if stack1_bitui.top() in left_unari or stack1_bitui.top() in right_unari:
                    result = calculate_unary_operation(stack1_bitui.pop(), stack2.pop())
                    stack1_bitui.push(result)
                else:
                    stack2.push(stack1_bitui.pop())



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


def calculate_unary_operation( num, op):
    num = int(num)

    if op == "~":
        return -1 * num
    elif op == "!":
        return math.factorial(num)



trystack = Stack()
trystack = postfix("23+67*3!")
print(trystack)


