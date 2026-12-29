def factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative number...")
    result = 1
    for i in range(1, number + 1):
        result *= i
    return result


assert factorial(0) == 1
assert factorial(1) == 1
assert factorial(5) == 120
assert factorial(3) == 6

print("All tests passed!")


"""===============================================================
Working principle:
- Factorial means multiplying a positive integer by all positive integers below it.
- The loop multiplies each number into result.
- 0! and 1! are both 1.
- Negative inputs raise a ValueError.
"""
