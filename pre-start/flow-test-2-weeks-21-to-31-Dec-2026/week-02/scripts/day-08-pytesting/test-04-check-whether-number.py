# Create a function that checks whether a number is positive, negative, or zero
def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"


print(check_number(10))
print(check_number(-4))
print(check_number(0))

"""Working principle:
- The function receives a number.
- if checks whether it is greater than zero.
- elif checks whether it is less than zero.
- If neither condition is true, the number must be zero.
"""
