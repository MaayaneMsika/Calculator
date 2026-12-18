import math
from stack import Stack
from  hagdarot import kdimuiot, left_unari, right_unari
from helping_func import is_unary_minus, hisour_minus, is_number, is_hisour_mius, signed_minus,is_signed_minus, calculate_unary_operation, calculate_binary_operation

from asyncio.windows_events import NULL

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




def postfix(bitui):
    stack1_bitui = Stack()  # מחסנית הפלט
    stack2 = Stack()        # מחסנית האופרטורים
    minus_flag = False
    minus_unary_flag = False
    num = ""

    for item in bitui:
        if item.isdigit() or item == ".":
            num += item
        else:
            if item == "-":
                if minus_flag:
                    if is_hisour_mius(stack2):  # אם יש כבר מינוס לפני או +
                        hisour_minus(stack2)
                        minus_flag = False

                    elif is_signed_minus(stack1_bitui): #אם יש מספר או שהמחסנית ריקה
                        minusnum = str(signed_minus(stack1_bitui))
                        stack1_bitui.pop()
                        stack1_bitui.push(minusnum)

                else:
                    minus_flag = True
            else:
                if num != "":
                    if minus_flag:
                        num = "-" + num
                        minus_flag = False

                    stack1_bitui.push(num)
                    num = ""

                if item == " ":
                    continue

                if item == "(":
                    if minus_flag:
                        #לבדוק אם הוא אונרי קודם?
                        minus_unary_flag = True
                        minus_flag = False

                    stack2.push(item) #מכניסה את האופרטור למחסנית



                elif item == ")":
                    while not stack2.is_empty() and stack2.top() != "(":
                        stack1_bitui.push(stack2.pop())

                    if stack2.is_empty():
                        raise ValueError("Mismatched parentheses")


                    stack2.pop()  # הוצאת הסוגר הפותח

                    if minus_unary_flag:
                        stack1_bitui.push("-u")
                        minus_unary_flag = False


                else:

                    if minus_flag:
                        stack2.push("-")

                        minus_flag = False

                    operat = item

                    while (not stack2.is_empty() and stack2.top() != "(" and kdimuiot[stack2.top()] >= kdimuiot[operat]):
                        stack1_bitui.push(stack2.pop())

                    stack2.push(operat)

    if num != "":
        stack1_bitui.push(num)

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
                        result = calculate_binary_operation(stack1_bitui.pop(), stack2.pop(), stack2.pop())
                        stack1_bitui.push(result)
                    else:
                        stack2.push(stack1_bitui.pop())
            else:
                if stack1_bitui.top() in left_unari or stack1_bitui.top() in right_unari:
                    u_op = stack1_bitui.pop()
                    if stack1_bitui.top() in kdimuiot:
                        b_op = stack1_bitui.pop()
                        right = stack1_bitui.pop()
                        left = stack1_bitui.pop()
                        result = calculate_unary_operation(u_op, calculate_binary_operation(left, right, b_op))
                    else:
                        result = calculate_unary_operation(u_op, stack1_bitui.pop())
                    print(result)
                    stack2.push(result)

                else:
                    stack2.push(stack1_bitui.pop())

    return stack2




trystack = Stack()
trystack = postfix("-4*-(2+8)+9+~2")
print(trystack)
print(hishuv(trystack))




