# CB 1st Functions

funny_num = 67

def hello(name="Test"):
    print(f"Hello, {name}!")
    print("This function does not return anything. It prints the statement within the function. It also takes in a name parameter which has a default vaule of 'Test'.")

def addition():
    while True:
        num1 = input("Enter a number:\n")
        try:
            num1 = int(num1)
        except:
            print("Please enter an actual number.")
            continue

        num2 = input("Enter another number:\n")
        try:
            num2 = int(num2)
        except:
            print("Please enter an actual number.")
            continue

        break

    print(f"{num1} + {num2} = {num1 + num2}")

    print("This function does not take in any parameters, as all the neccesary parameters are obtained within the function.")

def multiplication():
    while True:
        num1 = input("Enter a number:\n")
        try:
            num1 = int(num1)
        except:
            print("Please enter an actual number.")
            continue

        num2 = input("Enter another number:\n")
        try:
            num2 = int(num2)
        except:
            print("Please enter an actual number.")
            continue

        break

    print("This function returns the result of num1 * num2.")
    return num1 * num2

def global_function():
    global funny_num

    print("This function uses the global keyword to get a variable that is not used as a parameter is the function, in this case, funny_num. It then adds three to that number, which changes the outside variable.")
    print("Note: In almost all cases, using global variables is not reccomended.")

    funny_num += 3

    print(f"New funny_num: {funny_num}")

hello("Ms. LaRose")
hello()

addition()

mult_result = multiplication()

print(f"Multiplication Result: {mult_result}")

global_function()