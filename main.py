import math
from stack import Stack
from  hagdarot import kdimuiot, left_unari, right_unari, binary
from helping_func import is_unary_minus, hisour_minus, is_number, is_hisour_mius, signed_minus,is_signed_minus, calculate_unary_operation, calculate_binary_operation,tokenize


def postfix(bitui):
    stack1_bitui = Stack()  # מחסנית הפלט
    stack2 = Stack()        # מחסנית האופרטורים

    tokens = tokenize(bitui)

    expect_operand = True
    previous_token = None
    signed_minus_flag = False

    for i, item in enumerate(tokens):

        # מספר
        if is_number(item):
            if signed_minus_flag:
                item = "-" + item
                signed_minus_flag = False

            stack1_bitui.push(item)
            expect_operand = False

        # מינוס
        elif item == "-":

            if not expect_operand:
                # מינוס בינארי
                operat = "-"

                while (not stack2.is_empty()
                       and stack2.top() != "("
                       and kdimuiot[stack2.top()] >= kdimuiot[operat]):
                    stack1_bitui.push(stack2.pop())

                stack2.push(operat)
                expect_operand = True

            else:
                if (previous_token is None
                        or previous_token == "("
                        or previous_token == "-"):
                    stack2.push("-u")

                elif i + 1 < len(tokens) and tokens[i + 1] == "(":
                    stack2.push("-u")

                else:
                    signed_minus_flag = True

        # סוגר פותח
        elif item == "(":
            stack2.push(item)
            expect_operand = True

        # סוגר סוגר
        elif item == ")":
            while not stack2.is_empty() and stack2.top() != "(":
                stack1_bitui.push(stack2.pop())

            if stack2.is_empty():
                raise ValueError("Mismatched parentheses")

            stack2.pop()

            if not stack2.is_empty() and stack2.top() == "-u":
                stack1_bitui.push(stack2.pop())

            expect_operand = False

        # שאר האופרטורים
        elif item in binary:
            if expect_operand:
                raise ValueError("Invalid expression")

            operat = item

            while (not stack2.is_empty()
                   and stack2.top() != "("
                   and not (stack2.top() == "-u" and operat == "^")
                   and kdimuiot[stack2.top()] >= kdimuiot[operat]):
                stack1_bitui.push(stack2.pop())

            stack2.push(operat)
            expect_operand = True

        else:
            raise ValueError("Invalid token")

        previous_token = item

    if signed_minus_flag:
        raise ValueError("Missing number after minus")

    if expect_operand and tokens:
        raise ValueError("Invalid expression")

    while not stack2.is_empty():
        if stack2.top() == "(":
            raise ValueError("Mismatched parentheses")

        stack1_bitui.push(stack2.pop())

    return stack1_bitui



def hishuv(stack1_bitui):
    stack2 = Stack()
    stack_temp = Stack()
    while not stack1_bitui.is_empty():
        if is_number(stack1_bitui.top()):

            if stack2.is_empty():
                stack2.push(stack1_bitui.pop())
            else:
                if is_number(stack2.top()):
                    result = calculate_binary_operation(stack1_bitui.pop(), stack2.pop(), stack2.pop())
                    stack1_bitui.push(result)

                elif stack2.top() in left_unari or stack2.top() in right_unari:
                    result = calculate_unary_operation(stack2.pop(), stack1_bitui.pop())
                    stack1_bitui.push(result)
                else:
                    stack2.push(stack1_bitui.pop())
        else:
            stack2.push(stack1_bitui.pop())

    return stack2




#trystack = Stack()
#trystack = postfix("-4*-(2+8)+9+~2")
#print(trystack)
#print(hishuv(trystack))



trystack = postfix("--2^2")
print(trystack)
print(hishuv(trystack))




