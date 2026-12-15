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
            "!":6, }


class Left_Unary: #import Unary
    def __init__(self, op, left, right):
        #super op
        self.left = left

class Right_Unary:
    def __init__(self, right):
        #super op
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



def postfix(bitui):
    prefix_str = NULL
    stack1 = Stack()
    stack2 = Stack()


    for item in bitui:
        if int(item) >=0 or int(item) <=9:
            stack1.push(int(item))
        else:
            if stack2.is_empty():
                stack2.push(item)
            else:
                if kdimuiot[item]>stack2.top():
                    stack2.push(item)
                else:
                    stack1.push(stack2.pop())
                    stack2.push(item)




    while not stack2.is_empty():
        stack1.push(stack2.pop())

    postfix_str  =NULL
    while not stack1.is_empty():
        postfix_str += stack1.pop()

    return stack1#postfix_str


def hishuv(stack1):
    stack2 = Stack()

    while not stack1.is_empty():
        if stack1.top



