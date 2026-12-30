# Write a division function and handle division by zero
def divide(a, b):
    try:
        return a / b

    except ZeroDivisionError:
        return "cannot devide by zero"


print(divide(10, 2))
print(divide(10, 0))
print(divide(0, 5))

"""Working principle:
- The function receives two numbers.
- Python attempts division inside try.
- If the second number is zero, ZeroDivisionError occurs.
- The except block handles the error instead of allowing it to terminate the program.
"""
