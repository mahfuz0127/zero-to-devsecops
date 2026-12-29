def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


assert check_even_odd(4) == "Even"
assert check_even_odd(0) == "Even"
assert check_even_odd(1) == "Odd"

print("All tests passed!")


"""=====================================
Working principle:

The modulus operator % returns the remainder after division.
- If the remainder is 0, the number is even.
- Otherwise, the number is odd.
"""
