try:
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))
    
    result = first / second
    print(f"Result: {result}")
    
except ValueError:
    print("Please enter valid number...")
except ZeroDivisionError:
    print("Cannot devided by zero...")
finally:
    print("Calculation finished...")

"""====================================================
Working principle:
- float() converts input into decimal numbers.
- ValueError handles invalid numeric input.
- ZeroDivisionError handles division by zero.
- finally executes regardless of whether an exception occurs.
"""
