
print("simple calculator")
print("1. Add")
print("2. subtract")
print("3. multiply")
print("4. divide")

choice = input("choose operation(1/2/3/4):")
num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))
if choice == '1':
    print("Result:", num1 + num2)
elif choice =='2':
    print("Result:", num1 - num2)
elif choice =='3':
    print("Result:", num1 * num2)
elif chioce == '4':
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error! cannot divide by zero.")
else:
    print("Invalid choice")