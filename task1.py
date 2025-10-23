def factorial(num1):
    if num1==1:
        return num1
    return num1*factorial(num1-1)
num=int(input("Enter a number: "))
print(f'The factorial of {num} is: {factorial(num)}')