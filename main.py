
from stack import Stack
from  hagdarot import kdimuiot, left_unari, right_unari, binary
from helping_func import is_unary_minus, hisour_minus, is_number, is_hisour_mius, classify_minus,signed_minus,is_signed_minus, calculate_unary_operation, calculate_binary_operation,tokenize, handle_unary_operator, is_unary_operator, count_consecutive_minuses, get_minus_sign


def postfix(bitui):
    stack1_bitui = Stack()  # מחסנית הפלט
    stack2 = Stack()        # מחסנית האופרטורים

    tokens = tokenize(bitui)
    tokens = normalize_minus(tokenize(bitui))

    expect_operand = True
    previous_token = None
    signed_minus_flag = False
    signed_minus_sequence= False

    for i, item in enumerate(tokens):

        # מספר
        if is_number(item):
            if not expect_operand:
                raise ValueError("Invalid expression")

            if signed_minus_flag:
                if stack2.top() == "(":
                    stack2.pop()
                    stack2.push("-u")
                    stack2.push("(")
                    signed_minus_flag = False
                else:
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
                signed_minus_sequence = False

            else:
                if (previous_token is None or previous_token == "("):
                    stack2.push("-u")

                elif i + 1 < len(tokens) and tokens[i + 1] == "(":
                    stack2.push("-u")

                else:
                    signed_minus_flag = not signed_minus_flag
                    signed_minus_sequence = True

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

            if not stack2.is_empty() and stack2.top() == "-u":
                stack1_bitui.push(stack2.pop())

            expect_operand = False

        elif is_unary_operator(item):
            expect_operand = handle_unary_operator(item, stack2, expect_operand, stack1_bitui)

        # שאר האופרטורים
        elif item in binary:
            if expect_operand:
                raise ValueError("Invalid expression")

            operat = item

            while (not stack2.is_empty() and stack2.top() != "(" and not (stack2.top() == "-u" and operat == "^") and kdimuiot[stack2.top()] >= kdimuiot[operat]):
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
                    result = calculate_unary_operation(stack1_bitui.pop(), stack2.pop())
                    stack1_bitui.push(result)
                else:
                    stack2.push(stack1_bitui.pop())
        else:
            stack2.push(stack1_bitui.pop())

    return stack2

def normalize_minus(tokens):
    new_tokens = []
    expect_operand = True

    for item in tokens:

        if item == "-":

            if not expect_operand:
                # מינוס בינארי
                new_tokens.append("-")
                expect_operand = True

            else:
                previous_token = new_tokens[-1] if new_tokens else None

                if previous_token is None or previous_token == "(" or previous_token == "-u":
                    new_tokens.append("-u")

                elif previous_token in binary or previous_token == "-s":
                    new_tokens.append("-s")

                else:
                    raise ValueError("Invalid expression")

        else:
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

tests = [
    "2-3",
    "2+-3",
    "2+--3",
    "2---3",
    "---3",
    "(-3)",
    "2*-(3+4)",
    "2+--(3+4)",
    "2--2^2"
]

for expression in tests:
    tokens = tokenize(expression)
    print(expression, "->", normalize_minus(tokens))