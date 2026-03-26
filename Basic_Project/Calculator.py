HISTORY_FILE = 'history.txt'

def show_history():
    files = open(HISTORY_FILE , 'r')
    lines = files.readlines()
    if(len(lines) == 0):
        print("No history found.")
    else:
        print("Calculation History")
        for line in reversed(lines):
            print(line.strip())
        files.close()            

def clear_history():
    files = open(HISTORY_FILE , 'w')
    files.close()
    print("History Cleared")


def save_to_history(expression , result):
    files = open(HISTORY_FILE , 'a')
    files.write(f"{expression}  =  {str(result)}\n")
    files.close()

def calculate(user_input):
    parts = user_input.split()
    if(len(parts)!= 3):
        print("Invalid input format. Please enter in the format: number operator number (e.g., 2 + 3)\n" )
        return 
    num1 = float(parts[0])
    operator = parts[1]
    num2 = float(parts[2])

    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 !=0:
            result = num1 / num2
        else:
            print("Error: Division by zero is not allowed.")
            return 
    else:
        print("Invalid operator. Please use one of the following: +, -, *, /")
        return
    
    if int(result) == result:
        result = int(result)

    print(f"Result: {result}")
    save_to_history(user_input , result)


def main():
    print("Welcome to the Simple Calculator! Enter your calculations in the format: number operator number (e.g., 2 + 3) or Command: history to view history, clear to clear history, or exit to quit.  \n")

    while True:
        user_input = input("Enter your calculation or command: ")
        if user_input == 'history':
            show_history()
        elif user_input == 'clear':
            clear_history()
        elif user_input == 'exit':
            print("Thanks for using the Simple Calculator! Goodbye!")
            break
        else:
            calculate(user_input)

main()