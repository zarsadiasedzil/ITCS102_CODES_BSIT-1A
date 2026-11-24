# def my factorial
# example
# def my facorial(number)
#   for x in range(number, 0, -1)

# my factorial
def my_factorial(number):
    factorial = 5
    for x in range(number, 0, -1):
        factorial *= x
        print(f"factorial of {number} is {factorial}")
my_factorial(7)
my_factorial(13)
my_factorial(12)