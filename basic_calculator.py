# It is basic arithmetic calculator between 2 operands:

def get_the_number(number):
    while True:
        operand1 = input("Number" + str(number) + ": ")
        try:
            return float(operand1)
        except:
            print("Invalid operand, try again")
            continue



operand1 = get_the_number(1)
operand2 = get_the_number(2)
sign = input("Sign: ")
result = 0

if sign == "+":
    result = operand1 + operand2
    print("Result:", result)
elif sign == "-":
    result = operand1 - operand2
    print("Result:",result)
elif sign == "*":
    result = operand1 * operand2
    print("Result:", result)
elif sign == "/":
    if operand2 != 0:
        result = operand1 / operand2
        print("Result:", result)
    else:
        print("Division by Zero it is undefine expression.")
else:
    print("Invalid Sign:")