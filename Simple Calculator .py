# Simple Calculator in Python

print("----- SIMPLE CALCULATOR -----")

# Taking input from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nSelect Operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)\n")

choice = input("Enter your choice (1/2/3/4): ")

# Performing operations using if-else
if choice == '1':
    result = num1 + num2
    print("\nResult:", result)

elif choice == '2':
    result = num1 - num2
    print("\nResult:", result)

elif choice == '3':
    result = num1 * num2
    print("\nResult:", result)

elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print("\nResult:", result)
    else:
        print("\nError: Division by zero is not allowed!")

else:
    print("\nInvalid input! Please select a valid operation.")
