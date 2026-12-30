def check_string(text):
    if not text:
        return "String is empty"
    else:
        return "String is not empty"


assert check_string("") == "String is empty"
assert check_string("Python") == "String is not empty"

print("All test passed!")


"""===================================================
Working principle:

An empty string "" is considered false in Python. A non-empty string is considered true.
"""
