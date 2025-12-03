# Name: Kasithat Panya
# Student ID: 6810545450


while True:
    try:
        expression = input("Enter expression: ")
        op = expression.split()

        if expression == "EXIT":
            break

        check = True
        for i in range(len(op)):
            if op[i] not in "+-*/" and i % 2 != 0:
                check = False
                break

        for i in range(len(op)):
            if i % 2 == 0 and op[i] not in "+-*/":
                float(op[i])

        if not check or op[-1] in "+-*/":
            print("Error: Invalid expression format.")

        else:
            try:
                while len(op) > 1:
                    num1 = float(op[0])
                    type = op[1]
                    num2 = float(op[2])

                    if type == "+":
                        total = num1 + num2
                    elif type == "-":
                        total = num1 - num2
                    elif type == "*":
                        total = num1 * num2
                    elif type == "/":
                        total = num1 / num2

                    op = op[3:]
                    op.insert(0, str(total))

                total = op[0]
                print(f"Result: {float(total):.1f}")

            except ZeroDivisionError:
                print("Error: Division by zero is not allowed.")

    except ValueError as error:
        error = str(error).replace("could not convert string to float: ", "")
        print(f"Error: Invalid number {error} in expression.")

print("Goodbye!")