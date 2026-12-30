def check_password(password):
    if len(password) < 8:
        return False
    return True

assert check_password("Python1234") == True
assert check_password("abc") == False
assert check_password("12345678") == True

print("All password tests passed!")

"""=============================================
Working principle:

len() counts the characters in a string. The function returns False if the password has fewer than eight characters.

Note: This is only a basic length check, not a complete password security system.
"""
