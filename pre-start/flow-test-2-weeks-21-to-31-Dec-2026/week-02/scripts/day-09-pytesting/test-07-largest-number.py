def largest_number(a, b):
    if a > b:
        return a
    elif b> a:
        return b
    else:
        return "equal"

assert largest_number(10, 5) == 10
assert largest_number(7, 10) == 10
assert largest_number(1, 1) == "equal"

print("All tests passed!")

"""====================================
Working principle:

The function compares two numbers using conditional statements and returns the larger value.
"""
