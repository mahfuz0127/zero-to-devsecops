try:
    number = int(input("Enter an integer number: "))
    print("Your number is: " + str(number))
except ValueError:
    print("Invalid input! Please enter an integer.")

"""Working principle:
- input() receives text from the user.
- int() attempts to convert the text into an integer.
- If conversion fails, Python raises ValueError.
- The except block displays a helpful message.
"""
