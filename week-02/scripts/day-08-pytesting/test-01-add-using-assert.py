# write an add() function and test using assert
def add(a, b):
    return a + b


assert add(5, 3) == 8
assert add(20, 10) == 30
assert add(-5, 5) == 0
assert add(0, 0) == 0

print("All addition tests passed!")

"""Working principle:
- `add()` receives two numbers.
- It returns their sum.
- Each `assert` compares the actual result with the expected result.
- If any assertion fails, Python raises an AssertionError and stops executing the remaining code.
"""