def calculate_average(a, b, c):
    total = a + b + c
    average = total / 3
    return average


assert calculate_average(10, 20, 30) == 20
assert calculate_average(5, 5, 5) == 5

print("All tests passed!")

"""==========================================
Working principle:

The function adds three numbers and divides the total by three.
"""
