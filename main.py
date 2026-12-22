from stack import Stack
from hagdarot import kdimuiot, left_unari, right_unari, binary
from helping_func import (
    is_number,
    calculate_unary_operation,
    calculate_binary_operation,
    tokenize,
    handle_unary_operator,
    is_unary_operator,
    normalize_minus,
)


#  פונקצת המרת ביטוי לביטוי סופי


def postfix(bitui):

    stack1_bitui = Stack()  # מחסנית הפלט
    stack2 = Stack()        # מחסנית האופרטורים

    tokens = normalize_minus(tokenize(bitui))

    expect_operand = True

    for item in tokens:

        # מספר
        if is_number(item):
            if not expect_operand:
                raise ValueError("Invalid expression")

            stack1_bitui.push(item)
            expect_operand = False

        # מינוס בינארי
        elif item == "-":
            if expect_operand:
                raise ValueError("Invalid expression")

            operat = "-"

            while (not stack2.is_empty() and stack2.top() != "("
                   and kdimuiot[stack2.top()] >= kdimuiot[operat]):
                stack1_bitui.push(stack2.pop())

            stack2.push(operat)
            expect_operand = True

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

            if (not stack2.is_empty()
                    and (stack2.top() == "-u"
                         or stack2.top() == "-s")):

                stack1_bitui.push(stack2.pop())

            expect_operand = False

        # מינוס סימן
        elif item == "-s":
            if not expect_operand:
                raise ValueError("Invalid expression")

            stack2.push("-s")
            expect_operand = True

        # אופרטורים אונריים
        elif is_unary_operator(item):
            expect_operand = handle_unary_operator(
                item, stack2, expect_operand, stack1_bitui)

        # שאר האופרטורים
        elif item in binary:
            if expect_operand:
                raise ValueError("Invalid expression")

            operat = item

            while (not stack2.is_empty() and stack2.top() != "("
                   and kdimuiot[stack2.top()] >= kdimuiot[operat]):
                stack1_bitui.push(stack2.pop())

            stack2.push(operat)
            expect_operand = True

        else:
            raise ValueError("Invalid token")

    if expect_operand:
        raise ValueError("Invalid expression")

    while not stack2.is_empty():
        if stack2.top() == "(":
            raise ValueError("Mismatched parentheses")

        stack1_bitui.push(stack2.pop())
    return stack1_bitui


#    פוקנציה המחשבת את הביטוי הסופי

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
                elif (stack2.top() in left_unari
                      or stack2.top() in right_unari):
                    result = calculate_unary_operation(
                        stack1_bitui.pop(), stack2.pop()
                    )
                    stack1_bitui.push(result)

                else:
                    stack2.push(stack1_bitui.pop())

        else:
            stack2.push(stack1_bitui.pop())
    return stack2


#            משתמש


if __name__ == "__main__":

    bitui = input("Enter an expression: ")

    try:
        result = hishuv(postfix(bitui))
        print("Result:", result.top())

    except (ValueError, ZeroDivisionError, OverflowError) as e:
        print("Error:", e)
