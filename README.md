1️⃣ Display Program Title
print("----- SIMPLE CALCULATOR -----")


Prints a heading to show the program has started.

This is only for user readability.

2️⃣ Taking Input from the User
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))


input() takes input as text

float() converts the text into a decimal number

Allows calculations with integers and decimals (e.g., 5, 3.5)

📌 Example:

Enter first number: 10
Enter second number: 2

3️⃣ Display Operation Menu
print("\nSelect Operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)\n")


Shows available operations

\n adds a new line for better formatting

4️⃣ Taking User’s Choice
choice = input("Enter your choice (1/2/3/4): ")


Stores the user’s choice as a string

Example: '1', '2', '3', '4'

🔁 Decision Making Using if-elif-else
➕ Addition
if choice == '1':
    result = num1 + num2
    print("\nResult:", result)


Adds the two numbers

Prints the result

➖ Subtraction
elif choice == '2':
    result = num1 - num2
    print("\nResult:", result)


Subtracts num2 from num1

✖ Multiplication
elif choice == '3':
    result = num1 * num2
    print("\nResult:", result)


Multiplies the numbers

➗ Division (With Safety Check)
elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print("\nResult:", result)
    else:
        print("\nError: Division by zero is not allowed!")


Checks if num2 is not zero

Prevents runtime error

Shows an error message if dividing by zero

📌 Example:

Error: Division by zero is not allowed!

❌ Invalid Choice
else:
    print("\nInvalid input! Please select a valid operation.")


Runs when the user enters anything other than 1–4

Improves user experience and program safety

✅ Key Concepts Used

input() → User input

float() → Type conversion

if-elif-else → Decision making

Arithmetic operators → + - * /

Error handling → Division by zero

🧠 Summary

✔ Simple and beginner-friendly
✔ Uses condition checking
✔ Handles errors safely
✔ Good practice for Python basics
