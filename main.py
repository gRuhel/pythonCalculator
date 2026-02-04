from pythonCalculator.calculations import Calculator

calc = Calculator()

def get_user_input():
    num1 = float(input("Please input your first number: "))
    num2 = float(input("Please input your second number: "))
    return num1, num2

print("--------- Welcome to your Calculator ---------")

continuing = True
while continuing:
    print("\n")
    operator = input("Please input the relevant operator e.g. +, -, /, * :  ")
    
    if operator not in ['+', '-', '/', '*']:
        print("Invalid operator. Try Again")
        continue
    
    a,b = get_user_input()
     
    if operator == '+':
        result = calc.add(a,b)
        print(f"You have calculated {a} + {b}. Answer: {result}")
        print("\n")
    elif operator == '-':
        result = calc.subtract(a,b)
        print(f"You have calculated {a} - {b}. Answer: {result}")
        print("\n")
    elif operator == '*':
        result = calc.multiply(a,b)
        print(f"You have calculated {a} * {b}. Answer: {result}")
        print("\n")
    elif operator == '/':
        result = calc.divide(a,b) 
        print(f"You have calculated {a} / {b}. Answer: {result}")
        print("\n")
        
    
    choice = input("Enter 'r' to do another calculation or 'q' to quit.\n" )
    if choice == 'q':
        continuing = False
