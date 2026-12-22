from hagdarot import kdimuiot, binary, left_unari, right_unari
#  פונקציות עזר
#     פונקציה הבודקת אם זה מספר


def is_number(item):
    try:
        float(item)
        return str(item).count(".") <= 1 and str(item) != "."
    except (ValueError, TypeError):
        return False

#    פונקציה שמחזירה אם זה מספר שלם או עשרוני


def convert_number(num):
    if "." in str(num):
        return float(num)
    return int(num)

#  פונקציה המחשבת ביטוי בינארי


def calculate_binary_operation(left, right, op):

    left = convert_number(left)
    right = convert_number(right)

    if op == "+":
        return left + right
    elif op == "-":
        return left - right
    elif op == "*":
        return left * right
    elif op == "/":
        if right == 0:
            raise ValueError("Cannot divide by 0")

        if left % right == 0:
            return left // right

        return left / right
    elif op == "^":
        if left == 0 and right < 0:
            raise ValueError("Cannot raise 0 to a negative power")

        result = pow(left, right)

        if isinstance(result, complex):
            raise ValueError("Result is not a real number")

        return result
    elif op == "%":
        return left % right
    elif op == "$":
        return left if left > right else right
    elif op == "&":
        return left if left < right else right
    elif op == "@":
        return average(left, right)
    else:
        raise ValueError("Invalid binary operator")
#  פונקציה המחשבת ממוצע


def average(left, right):
    return (left + right)/2

#  פונקציה המחשבת ביטויים אונריים


def calculate_unary_operation(num, op):
    if op == "!":
        return factorial(num)
    elif op == "#":
        return sum_of_num(num)

    num = convert_number(num)

    if op == "~":
        return -num

    elif op == "-u":
        return -num

    elif op == "-s":
        return -num

    else:
        raise ValueError("Invalid unary operator")

# פונקציה המחשבת עצרת


def factorial(num):
    num = convert_number(num)

    if isinstance(num, float) and not num.is_integer():
        raise ValueError("Factorial requires an integer")

    if num < 0:
        raise ValueError("Factorial requires a non-negative integer")

    result = 1

    for i in range(1, num + 1):
        result *= i

    return result

#     פונקציה המחשבת את סכום הספרות במספר - אופרטור #


def sum_of_num(num):
    num = str(num)
    sum = 0
    for sifra in num:
        if sifra.isdigit():
            sum += int(sifra)
        elif sifra == ".":
            continue
        else:
            raise ValueError("Invalid expression")
    return sum

#  פונקציה שמקבלת ביטוי ומחזירה לי רשימה של הביטוי המופרד כל אופרנד ואופרטור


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

            if item.isspace():
                continue

            tokens.append(item)

    if num != "":
        tokens.append(num)

    return tokens

# פונציה מחזריה לי אם זה אונרי ימני או שמאלי


def is_unary_operator(item):
    return item in left_unari or item in right_unari

#  פונקציה המטפלת לי בביטויים האונרים- בסדר שלהם בביטוי הסופי ואם הביטוי תקין


def handle_unary_operator(item, stack2, expect_operand, stack1_bitui):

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
               and stack2.top()
               in left_unari+right_unari
               and kdimuiot[stack2.top()] >= kdimuiot[item]):
            stack1_bitui.push(stack2.pop())
        stack2.push(item)
        return False

#    פונציה המטפלת לי במינוסים לפני החישוב,
#    היא מקבלת את הרשימה של הביטוי המופרד
#    ומשנה את כל מינוס לפי סוג המינוס שהוא,
#    ובודקת ביטוי לא תקין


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
                previous_token = new_tokens[-1] \
                    if new_tokens else None

                if (previous_token is None
                        or previous_token == "("
                        or previous_token == "-u"):
                    new_tokens.append("-u")

                elif (previous_token in binary
                      or previous_token == "-s"
                      or previous_token == "~"):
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
