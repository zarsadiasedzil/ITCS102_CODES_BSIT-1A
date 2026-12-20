# ITCS102 Final Project  
# Fundamentals of Python Programming - Basic Menu

# FILL UP PERSONAL INFORMATION TO PROCEED   
print ("Welcome to the Fundamentals of Python Programming Menu!")
name = input("What's your name? ")
print (f"Hello, {name}! Let's get started.")
continue_program = input("Let's get started.(True/False): ")
True == "true"
if continue_program == "true" or continue_program == "True":
    print ("Great! Let's proceed to the menu.")
    print ("You can select a topic from the menu to learn more about Python programming.")
elif continue_program == "false" or continue_program == "False":
    print ("Thank you for using the Fundamentals of Python Programming Menu!")
    print ("Goodbye!")
    exit ()
else:
    print ("Please try again later. Thank you for using the Fundamentals of Python Programming Menu!")
    print ("Invalid input! Please enter True/TRUE or False/FALSE.")
    exit ()

# MAIN MENU OF THE PROGRAM
def main_menu():
    while True:
        print("\n _______________________________________________________________________")
        print ("|              FUNDAMENTALS OF PYTHON MENU PROGRAMMING                  |")
        print ("|=======================================================================|")
        print ("|To access the following topics, select a number from 1-8 and 0 to exit:|")
        print ("|=======================================================================|")
        print ("|1. Print Statements                                                    |")
        print ("|2. Variables                                                           |")
        print ("|3. Operators                                                           |")
        print ("|4. Conditionals                                                        |")
        print ("|5. Loops                                                               |")
        print ("|6. Lists                                                               |")
        print ("|7. Functions                                                           |")
        print ("|8. Run Your Own Python Program                                         |")
        print ("|0. Exit                                                                |")
        print (" ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
        choice = input("Select a topic (0-8): ")
        if choice == "1":
            print_examples()
        elif choice == "2":
            variable_examples()
        elif choice == "3":
            operator_examples()
        elif choice == "4":
            conditional_examples()
        elif choice == "5":
            loop_examples()
        elif choice == "6":
            list_examples()
        elif choice == "7":
            function_examples()
        elif choice == "8":
            user_program()
        elif choice == "0":
            print("\nThank you for using")
            print("Fundamentals of Python Menu!")
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1-8 and 0 to exit.")

# 1st THE PRINT STATEMENTS
def print_examples():
    while True:
        print ("\n--- PRINT STATEMENTS ---")
        print ("1. Common Print Statement")
        print ("2. Multiple Print Statements")
        print ("3. Print with Variables")
        print ("0. Return to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            print ("\"Hello, World!\" is the common first program in Python.")
        elif choice == "2":
            print ("Welcome to Python! Now it's time to learn the basics.")
            print ("Learning Python is fun and rewarding.")
        elif choice == "3":
            name = "Student"
            print ("Hello, Welcome to Programming, What's your name?", name)
        elif choice == "0":
            break
        else:
            print ("Choose a valid option!(1-3 or 0 to exit)")

# 2nd THE VARIABLES
def variable_examples ():
    while True:
        print ("\n--- VARIABLES ---")
        print ("1. String Variable")
        print ("2. Integer Variable")
        print ("3. Multiple Variables")
        print ("0. Return to Main Menu")
        choice = input ("Enter your choice: ")
        if choice == "1":
            name = "Juan"
            print ("Name: \"",name,"\" is a string variable.")
        elif choice == "2":
            age = "18"
            print ("Age: \"",age,"\" is an integer variable.")
        elif choice == "3":
            name = "Maria"
            age = "18"
            course = "BSIT"
            print ("Name: \"",name,"\" is a string variable.")
            print ("Age: \"",age,"\" is an integer variable.")
            print ("Course: \"",course,"\" is a string variable.")
        elif choice == "0":
            break
        else:
            print ("Invalid choice! Please select 1-3 or 0 to exit.")

# 3rd THE OPERATORS
def operator_examples():
    while True:
        print ("\n--- OPERATORS ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Comparison")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "0":
            break
        elif choice in ["1", "2", "3", "4", "5"]:
            if choice in ["1", "2", "3", "4"]:
                num1 = float(input("Enter your first number: "))
                num2 = float(input("Enter your second number: "))
                if choice == "1":
                    print ("To find the sum of two numbers, we need to add first number to the second.")
                    print("Result:", num1 + num2)
                elif choice == "2":
                    print ("To find the difference of two numbers, we need to subtract second number from the first.")
                    print("Result:", num1 - num2)
                elif choice == "3":
                    print ("To find the product of two numbers, we need to multiply the first number by the second.")
                    print("Result:", num1 * num2)
                elif choice == "4":
                    if num2 != 0:
                        print ("To find the quotient of two numbers, we need to divide the first number by the second.")
                        print("Result:", num1 / num2)
                    else:
                        print("Cannot divide by zero!")
                elif choice == "5":
                    print ("To compare two numbers, we need to check their relationship.")
                    print("First number is greater:", num1 > num2)
                    print("Numbers are equal:", num1 == num2)
            else:
                print("Please enter valid numbers! Choose 1-5 or 0.")
        else:
            print("Invalid choice! Please select 1-5 or 0 to exit.")

# 4th THE CONDITIONAL STATEMENTS
def conditional_examples():
    while True:
        print("\n--- CONDITIONAL STATEMENTS ---")
        print("1. Positive or Negative")
        print("2. Even or Odd")
        print("3. Grade Evaluation")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            if True:
                number = float(input("Enter a number: "))

                if number > 0:
                    print("The number is greater than zero, therefore it is positive.")
                elif number < 0:
                    print("The number is less than zero, therefore it is negative.")
                else:
                    print("The number is zero, therefore it is neither positive nor negative.")
            else:
                print("Invalid number!")
        elif choice == "2":
            if True:
                number = int(input("Enter an integer: "))

                if number % 2 == 0:
                    print("The number is even.")
                else:
                    print("The number is odd.")
            else:
                print("Please enter a whole number.")
        elif choice == "3":
            if True:
                grade = float(input("Enter your grade: "))
                if grade > 95:
                    print("Outstanding!")
                elif grade >= 90:
                    print("Excellent!")
                elif grade >= 85:
                    print("Very Good!")
                elif grade >= 80:
                    print("Good!")
                elif grade >= 75:
                    print("Passed!")
                elif grade >= 0:
                    print("Failed.")
                else:
                    print("Invalid grade!")
            else:
                print("Please enter a valid grade.")
        elif choice == "0":
            break
        else:
            print("Invalid choice! Please select 1-3 or 0 to exit.")

# 5th THE LOOPS
def loop_examples():
    while True:
        print("\n--- LOOPS ---")
        print("1. For Loop")
        print("2. While Loop")
        print("3. Multiplication Table")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            for x in range(6):
                print(x)
        elif choice == "2":
            number = 1
            while number <= 5:
                print(number)
                number += 1
        elif choice == "3":
            if True:
                number = int(input("Enter a number: "))
                for x in range(1, 11):
                    print(number, "x", x, "=", number * x)
            else:
                print("Please enter a whole number.")
        elif choice == "0":
            break
        else:
            print("Invalid choice! Please select 1-3 or 0 to exit.")

# 6. LISTS
def list_examples():
    fruits = ["Orange", "Apple", "Mango", "Peach", "Banana", "Grapes", "Pineapple", "Strawberry", "Watermelon", "Cherry"]
    while True:
        print("\n--- LISTS ---")
        print("1. Display a List all Items")
        print("2. Add an Item more to the List")
        print("3. Remove an Item from the List")
        print("4. Access an Item by Index")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            print ("Current List of Fruits:")
            print("Fruits:", fruits)
        elif choice == "2":
            print ("To add an item to the list, please enter the name of the fruit you want to add.")
            print ("Current List:", fruits)
            item = input("Enter a fruit to add: ")
            fruits.append(item)
            print("Updated List:", fruits)
        elif choice == "3":
            print ("To remove an item from the list, please enter the name of the fruit you want to remove.")
            print("Current List:", fruits)
            item = input("Enter a fruit to remove: ")
            if item in fruits:
                fruits.remove(item)
                print("Updated List:", fruits)
            else:
                print ("Fruit not found in the list. Please enter a valid fruit name.")
                print("Item not found!")
        elif choice == "4":
            print ("To access an item by index, please enter the index number (0-9) of the fruit you want to access.")
            print("Current List:", fruits)
            if True:
                print ("Available Indices: 0-9")
                index = int(input("Enter index (0-9): "))
                print("Selected Item:", fruits[index])
            else:
                print("Invalid index!")
        elif choice == "0":
            break
        else:
            print("Invalid choice! Please select 1-4 or 0 to exit.")

# 7. FUNCTIONS
def greet(name):
    print("Hello,", name)
    print("Welcome to Simple Python Programming! Thank you for using the Fundamentals of Python Programming Menu!")
    print("Goodbye!")
def add_numbers(a, b):
    return a + b
def function_examples():
    while True:
        print("\n--- FUNCTIONS ---")
        print("1. Greeting Function")
        print("2. Addition Function")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")
        if choice == "1":
            name = input("Enter your name: ")
            greet(name)
        elif choice == "2":
            if True:
                num1 = float(input("Enter your first number: "))
                num2 = float(input("Enter your second number: "))
                print ("To find the sum of two numbers, we need to add first number to the second.")
                result = add_numbers(num1, num2)
                print("Sum:", result)
            else:
                print("Please enter valid numbers.")
        elif choice == "0":
            break
        else:
            print("Invalid choice! Please select 1-2 or 0 to exit.")

# 8. USER-DEFINED PROGRAM
def user_program():
    print("\n--- RUN YOUR OWN PYTHON PROGRAM ---")
    print("Enter your Python code below.")
    print("Type END or end when finished.")
    print("\nExample:")
    print("name = input('Enter your name: ')")
    print("print('Hello', name)")
    code_lines = []
    while True:
        line = input(">>> ")
        if line.strip().upper() == "END":
            if line.strip().lower() == "end":
                break
        code_lines.append(line)
    code = "\n".join(code_lines)
    if not code.strip():
        print("No code was entered.")
        return
    elif True:
        exec(code)
        print("Program executed successfully!")
    else:
        print("Error occurred while executing the program.")

# TO START THE PROGRAM
if __name__ == "__main__":
    main_menu()