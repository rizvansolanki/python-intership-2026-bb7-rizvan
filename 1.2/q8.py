
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

    print("Result:", result)

except ValueError:
    print("Invalid input.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

# Expected Output - Test Case 1:
# Enter first number: 10
# Enter second number: 2
# Result: 5.0
#
# Expected Output - Test Case 2:
# Enter first number: 10
# Enter second number: 0
# Cannot divide by zero.
#
# Expected Output - Test Case 3:
# Enter first number: abc
# Enter second number: 2
# Invalid input.