result = 0

def main():  
    resume = True  
    num1 = input("Please enter the fiirst number: ")
    
    while resume:
        operator = input("Please enter the operator (+, -, *, /): ")
        num2 = input("Please enter the second number: ")
        calculation(num1, operator, num2)
        print(f"The result is: {result}. Do you want to perform another calculation? (yes/no)")
        if input().lower() == "yes":
            resume = True
            num1 = result
        else:
            resume = False

def calculation(num1, operator, num2):
    global result
    if operator == "+":
        result = float(num1) + float(num2)
    elif operator == "-":
        result = float(num1) - float(num2)
    elif operator == "*":
        result = float(num1) * float(num2)
    elif operator == "/":
        result = float(num1) / float(num2)
    else:
        print("Invalid operator")
        result = None

if __name__ == "__main__":
    main() 