def handle_IndexError():
    number = [10, 20, 30, 40, 50]

    try:
        index = int(input("Enter list index: "))
        print("Value:", number[index])
    except ValueError:
        print("Please enter a valid integer.")
    except IndexError:
        print("Index is outside the list.")


handle_IndexError()

"""==================================================================
Working principle:

Python list indexes start from 0. If you access an index that does not exist, Python raises IndexError.
"""
