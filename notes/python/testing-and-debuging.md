# **Testing and Debugging in Python**

Testing and debugging are two important parts of programming. They help us make sure our code works correctly, find mistakes, and fix problems.

- **Testing:** Checking whether a program works as expected.
- **Debugging:** Finding, understanding, and fixing errors in a program.

# **1. What Is Testing?**

Testing means running code with different inputs and checking whether the actual output matches the expected output.

For example:

```python
def add(a, b):
    return a + b

result = add(5, 3)

print(result)
```

**Output:**

```plaintext
8
```

We expect `add(5, 3)` to return `8`. Testing helps us verify that it does.

### **Why Do We Need Testing?**

1. To find mistakes before users encounter them.
2. To make sure functions return correct results.
3. To prevent old code from breaking when we add new features.
4. To improve code quality and reliability.
5. To make large projects easier to maintain.

# **2. Types of Errors in Python**

Python errors are commonly divided into three categories.

## **2.1 Syntax Errors**

A syntax error occurs when Python cannot understand the structure of the code.

Example:

```python
if 10 > 5
    print("10 is greater")
```

**Error:**

```plaintext
SyntaxError: expected ':'
```

**Fixed code:**

```python
if 10 > 5:
    print("10 is greater")
```

**Working principle:**

Python checks whether the code follows its syntax rules. If something is written incorrectly, Python reports a syntax error before executing the affected code.

Common syntax mistakes:

- Missing colon `:`
- Missing closing brackets `)`
- Incorrect indentation
- Missing quotation marks
- Incorrect keywords

## **2.2 Runtime Errors (Exceptions)**

Runtime errors happen while a program is executing.

Example:

```python
number = 10
result = number / 0

print(result)
```

**Error:**

```plaintext
ZeroDivisionError: division by zero
```

Python understands the code, but dividing by zero is not allowed.

Other common exceptions:

| Exception             | Meaning                                      |
| --------------------- | -------------------------------------------- |
| `ZeroDivisionError`   | Dividing by zero                             |
| `NameError`           | Using an undefined variable                  |
| `TypeError`           | Using an operation with an incompatible type |
| `ValueError`          | Correct type but invalid value               |
| `IndexError`          | Accessing an invalid list index              |
| `KeyError`            | Accessing a missing dictionary key           |
| `FileNotFoundError`   | File does not exist                          |
| `AttributeError`      | Accessing an unavailable attribute           |
| `ImportError`         | Importing something that cannot be found     |
| `ModuleNotFoundError` | Requested module cannot be found             |

Example:

```python
age = "20"
print(age + 5)
```

**Error:**

```plaintext
TypeError: can only concatenate str (not "int") to str
```

**Fixed code:**

```python
age = "20"
print(int(age) + 5)
```

**Output:**

```plaintext
25
```

## **2.3 Logical Errors**

A logical error occurs when the program runs without an exception but produces an incorrect result.

Example:

```python
length = 10
width = 5

area = length + width

print(area)
```

**Output:**

```plaintext
15
```

But the correct area of a rectangle is `length * width`.

**Fixed code:**

```python
length = 10
width = 5

area = length * width

print(area)
```

**Output:**

```plaintext
50
```

**Working principle:**

Python cannot automatically know whether your calculation or logic is correct. You must compare the result with what you expected.

# **3. What Is Debugging?**

Debugging is the process of finding and fixing problems in code.

Suppose you write:

```python
def calculate_average(a, b, c):
    total = a + b + c
    average = total / 2
    return average

print(calculate_average(10, 20, 30))
```

**Output:**

```plaintext
30.0
```

But the correct average is `20.0`.

The problem is:

```python
average = total / 2
```

It should be:

```python
average = total / 3
```

Debugging process:

1. Identify the unexpected result.
2. Find the section of code responsible.
3. Understand why the problem happens.
4. Fix the code.
5. Run the program again.
6. Test it with different inputs.

# **4. Using print() for Debugging**

The simplest debugging technique is using `print()` to inspect variable values.

Example:

```python
def calculate_total(price, quantity):
    total = price * quantity
    return total

result = calculate_total(100, 5)

print(result)
```

Suppose the result is incorrect. Add debugging statements:

```python
def calculate_total(price, quantity):
    print("Price:", price)
    print("Quantity:", quantity)

    total = price * quantity

    print("Total:", total)

    return total

result = calculate_total(100, 5)

print("Final result:", result)
```

**Output:**

```plaintext
Price: 100
Quantity: 5
Total: 500
Final result: 500
```

**Working principle:**

`print()` allows you to see what values variables contain at different stages of execution. This helps you identify where the logic starts producing unexpected results.

You can also print the type of a variable:

```python
age = "20"

print(age)
print(type(age))
```

**Output:**

```plaintext
20
<class 'str'>
```

This helps identify unexpected data types.

# **5. Using assert for Testing**

The `assert` statement checks whether a condition is true.

Syntax:

```python
assert condition, "Error message"
```

If the condition is `True`, the program continues.

If the condition is `False`, Python raises an `AssertionError`.

Example:

```python
age = 20

assert age >= 18, "Age must be at least 18"

print("You are eligible")
```

**Output:**

```plaintext
You are eligible
```

Now change the age:

```python
age = 15

assert age >= 18, "Age must be at least 18"

print("You are eligible")
```

**Output:**

```plaintext
AssertionError: Age must be at least 18
```

### **5.1 Testing Functions with assert**

Example:

```python
def add(a, b):
    return a + b


assert add(2, 3) == 5
assert add(10, 20) == 30
assert add(-5, 5) == 0

print("All tests passed!")
```

**Output:**

```plaintext
All tests passed!
```

**Working principle:**

Each `assert` checks a result against an expected value. If all conditions are true, the program reaches the final print statement.

### **Important Note**

`assert` is useful for development checks, but Python can disable assertions when running with optimization (`python -O`).

Do not use `assert` to validate important user input or enforce security rules. Use normal `if` statements and exceptions for those tasks.

# **6. Exception Handling**

Exception handling allows a program to respond to runtime errors instead of stopping unexpectedly.

Python provides:

- `try`
- `except`
- `else`
- `finally`
- `raise`

## **6.1 try and except**

Syntax:

```python
try:
    # Code that may cause an error

except:
    # Code executed if an error occurs
```

Example:

```python
try:
    number = int(input("Enter a number: "))
    result = 10 / number

    print(result)

except:
    print("Something went wrong!")
```

If the user enters `0`, the program handles the division error.

If the user enters `"hello"`, the program handles the conversion error.

However, catching every exception with a bare `except` can hide unexpected problems.

A better approach is to catch specific exceptions.

```python
try:
    number = int(input("Enter a number: "))
    result = 10 / number

    print("Result:", result)

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("Cannot divide by zero.")
```

**Working principle:**

1. Python executes the code inside `try`.
2. If no exception occurs, the `except` blocks are skipped.
3. If an exception occurs, Python looks for a matching `except` block.
4. The matching block handles the exception.

## **6.2 Multiple except Blocks**

You can handle different errors separately.

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Invalid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

except TypeError:
    print("Invalid data type.")
```

Each `except` block handles a specific type of exception.

## **6.3 else Block**

The `else` block executes only when the `try` block completes without an exception.

```python
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input.")

else:
    print("You entered:", number)
```

**Working principle:**

- Valid input: `else` executes.
- Invalid input: `except` executes.
- The `else` block does not execute when an exception occurs in `try`.

## **6.4 finally Block**

The `finally` block always executes whether an exception occurs or not.

```python
try:
    number = 10 / 2
    print(number)

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Program finished.")
```

**Output:**

```plaintext
5.0
Program finished.
```

Another example:

```python
try:
    number = 10 / 0

except ZeroDivisionError:
    print("Division error.")

finally:
    print("This block always executes.")
```

**Output:**

```plaintext
Division error.
This block always executes.
```

**Working principle:**

`finally` is commonly used for cleanup operations, such as closing files or releasing resources.

## **6.5 raise Keyword**

The `raise` keyword allows you to create an exception manually.

Example:

```python
age = 15

if age < 18:
    raise ValueError("Age must be 18 or above.")

print("Access granted.")
```

**Output:**

```plaintext
ValueError: Age must be 18 or above.
```

Another example:

```python
def withdraw(balance, amount):

    if amount <= 0:
        raise ValueError("Amount must be positive.")

    if amount > balance:
        raise ValueError("Insufficient balance.")

    return balance - amount


print(withdraw(1000, 500))
```

**Output:**

```plaintext
500
```

# **7. Understanding Error Messages and Tracebacks**

When Python encounters an unhandled exception, it displays a traceback.

Example:

```python
def divide(a, b):
    return a / b


def calculate():
    result = divide(10, 0)
    print(result)


calculate()
```

**Output:**

```plaintext
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

A traceback helps you understand where an error occurred.

### **How to Read a Traceback**

Pay attention to:

1. **File name:** Which file contains the error.
2. **Line number:** Where Python encountered the problem.
3. **Function name:** Which function was executing.
4. **Exception type:** What kind of error occurred.
5. **Error message:** Why the error happened.

**Important:** Start by reading the last line of the traceback. It usually contains the exception type and its message. Then follow the traceback upward to find the relevant line in your code.

# **8. Python Debugger (pdb)**

Python includes a built-in debugger called `pdb`.

It allows you to pause program execution, inspect variables, and execute code step by step.

## **8.1 Starting the Debugger**

You can start the debugger using:

```python
breakpoint()
```

Example:

```python
def calculate(a, b):
    total = a + b

    breakpoint()

    result = total * 2
    return result


print(calculate(10, 5))
```

When Python reaches `breakpoint()`, execution pauses and opens the debugger.

## **8.2 Common pdb Commands**

| Command       | Meaning                  |
| ------------- | ------------------------ |
| `n`           | Execute the next line    |
| `s`           | Step into a function     |
| `c`           | Continue execution       |
| `p variable`  | Print a variable's value |
| `pp variable` | Pretty-print a value     |
| `l`           | Show nearby source code  |
| `w`           | Show the current stack   |
| `q`           | Quit the debugger        |
| `h`           | Show help                |

Example debugger session:

```plaintext
(Pdb) p a
10

(Pdb) p b
5

(Pdb) p total
15

(Pdb) n
(Pdb) p result
30

(Pdb) c
30
```

**Working principle:**

The debugger pauses execution at a breakpoint. You can inspect variables and control how the program continues, making it easier to locate logical errors.

# **9. Testing with Python unittest**

Python provides a built-in testing framework called `unittest`.

It allows you to write organized and reusable tests.

## **9.1 Basic unittest Example**

Create a file named `calculator.py`:

```python
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b
```

Now create another file named `test_calculator.py`:

```python
import unittest

from calculator import add, subtract, multiply


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(5, 3), 8)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(4, 5), 20)


if __name__ == "__main__":
    unittest.main()
```

Run the test file:

```bash
python -m unittest -v
```

**Expected output:**

```plaintext
test_add ... ok
test_multiply ... ok
test_subtract ... ok

----------------------------------------------------------------------
Ran 3 tests

OK
```

## **9.2 Common unittest Assertions**

| Assertion              | Purpose                                               |
| ---------------------- | ----------------------------------------------------- |
| `assertEqual(a, b)`    | Checks whether two values are equal                   |
| `assertNotEqual(a, b)` | Checks whether two values are different               |
| `assertTrue(x)`        | Checks whether a condition is true                    |
| `assertFalse(x)`       | Checks whether a condition is false                   |
| `assertIsNone(x)`      | Checks whether a value is `None`                      |
| `assertIsNotNone(x)`   | Checks whether a value is not `None`                  |
| `assertIn(a, b)`       | Checks whether a value exists in a collection         |
| `assertNotIn(a, b)`    | Checks whether a value does not exist in a collection |
| `assertRaises(Error)`  | Checks whether code raises a specific exception       |

Example:

```python
import unittest


class TestExample(unittest.TestCase):

    def test_equal(self):
        self.assertEqual(10 + 5, 15)

    def test_true(self):
        self.assertTrue(10 > 5)

    def test_none(self):
        self.assertIsNone(None)

    def test_membership(self):
        self.assertIn("python", ["python", "java"])

    def test_exception(self):
        with self.assertRaises(ZeroDivisionError):
            10 / 0


if __name__ == "__main__":
    unittest.main()
```

**Working principle:**

A test case checks whether your program behaves as expected. If an assertion fails, `unittest` reports the failed test so you can investigate it.

# **10. Testing with pytest**

`pytest` is a popular third-party Python testing framework.

It offers a simple way to write and execute tests.

Unlike `unittest`, you do not need to create a test class for every group of tests.

### **10.1 Installing pytest**

On CachyOS or Arch Linux, you can use a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pytest
```

This avoids modifying the system-managed Python environment.

### **10.2 Basic pytest Example**

Create `calculator.py`:

```python
def add(a, b):
    return a + b


def multiply(a, b):
    return a * b
```

Create `test_calculator.py`:

```python
from calculator import add, multiply


def test_add():
    assert add(5, 3) == 8


def test_multiply():
    assert multiply(4, 5) == 20
```

Run:

```bash
pytest
```

For more detailed output:

```bash
pytest -v
```

**Expected output:**

```plaintext
test_calculator.py::test_add PASSED
test_calculator.py::test_multiply PASSED

2 passed
```

### **10.3 pytest Naming Rules**

By default, pytest discovers:

- Files named `test_*.py` or `*_test.py`.
- Functions whose names start with `test_`.
- Test methods whose names start with `test_`.

For example:

```python
def test_addition():
    assert 2 + 3 == 5
```

### **10.4 unittest vs pytest**

| Feature           | unittest        | pytest                      |
| ----------------- | --------------- | --------------------------- |
| Built into Python | Yes             | No                          |
| Installation      | Not required    | Required                    |
| Test structure    | Usually classes | Simple functions or classes |
| Assertions        | Special methods | Normal `assert`             |
| Plugins           | Supported       | Large plugin ecosystem      |
| Learning          | More structured | Often simpler to start      |

Both are useful. Learn the built-in `unittest` first, then explore `pytest`.

# **11. Test Cases and Edge Cases**

A test case is a specific input and expected output used to verify a program.

Consider this function:

```python
def is_even(number):
    return number % 2 == 0
```

Different test cases:

| Input | Expected output | Reason               |
| ----- | --------------- | -------------------- |
| `4`   | `True`          | Positive even number |
| `7`   | `False`         | Odd number           |
| `0`   | `True`          | Zero is even         |
| `-2`  | `True`          | Negative even number |
| `-5`  | `False`         | Negative odd number  |

### **What Are Edge Cases?**

Edge cases are unusual or boundary inputs that may expose problems in your code.

For example:

```python
def divide(a, b):
    return a / b
```

Important edge cases:

- `divide(10, 2)` — normal input.
- `divide(0, 5)` — zero numerator.
- `divide(10, 0)` — zero denominator.
- `divide(-10, 2)` — negative input.
- `divide(10, 0.5)` — decimal input.

**Working principle:**

Normal test cases check common situations. Edge cases check unusual or boundary situations that developers might overlook.

# **12. Unit Testing, Integration Testing, and System Testing**

Testing can happen at different levels.

## **12.1 Unit Testing**

Unit testing checks individual functions or small pieces of code separately.

Example:

```python
def square(number):
    return number * number


assert square(5) == 25
```

Here, only the `square()` function is tested.

## **12.2 Integration Testing**

Integration testing checks whether multiple functions or components work together correctly.

Example:

```python
def get_total(price, quantity):
    return price * quantity


def apply_discount(total, discount):
    return total - (total * discount / 100)


total = get_total(100, 2)
final_price = apply_discount(total, 10)

assert final_price == 180
```

Here, two functions work together.

## **12.3 System Testing**

System testing checks the complete application as a whole.

For example, in a banking application, you might test:

1. User login.
2. Account balance display.
3. Money transfer.
4. Transaction history.
5. Logout.

### **Comparison**

| Testing type        | What it checks                     |
| ------------------- | ---------------------------------- |
| Unit testing        | Individual functions or components |
| Integration testing | Communication between components   |
| System testing      | Complete application               |

# **13. Debugging in VS Code**

VS Code includes a graphical debugging interface that allows you to debug Python programs.

[Debugging Python in VS Code — Practical Data Science with Python](https://images.openai.com/static-rsc-4/c_hw8azeSV06eBfSJPh-AbFRuf1iS8dkZOXRBPHxb6dBGJxtGp6Jvqg5iaemnR2ailqlYVnhvmhbjwArhmiy3UvWdvNttrM6ocEPy_FWwvnPKDI5Owkz8wq4z36nu41oGpgGuc3jTWrBQDp6qTY-JKK3YeM1hYZ89RN5iZ48Sio?purpose=inline)

[practicaldatascience.org](https://www.practicaldatascience.org/notebooks/PDS_not_yet_in_coursera/20_programming_concepts/20_debugging_in_vscode.html?utm_source=chatgpt.com)

### **13.1 Set a Breakpoint**

A breakpoint pauses program execution at a selected line.

1. Open your Python file.
2. Click beside the line number.
3. A red dot appears.
4. Start debugging.

### **13.2 Start Debugging**

1. Open the Run and Debug panel.
2. Select the Python debugger.
3. Choose the appropriate configuration.
4. Start debugging.

You can also press `F5` to start debugging.

### **13.3 Important Debugging Controls**

| Control   | Purpose                                              |
| --------- | ---------------------------------------------------- |
| Continue  | Continue running until the next breakpoint           |
| Step Over | Execute the current line without entering a function |
| Step Into | Enter a function call                                |
| Step Out  | Finish the current function and return to its caller |
| Restart   | Restart the debugging session                        |
| Stop      | End debugging                                        |

### **13.4 Variables and Watch**

During debugging, you can:

- View current variable values.
- Add variables to the Watch section.
- Inspect the call stack.
- Check which function called another function.
- Pause and resume execution.

**Working principle:**

Instead of printing every variable manually, VS Code lets you inspect values while the program is paused.

# **14. Common Debugging Techniques**

Here are some practical methods developers use.

### **14.1 Read the Error Message**

Do not ignore error messages.

```python
print("Hello"
```

Python tells you that the code has a syntax problem.

Read the message and locate the relevant line.

### **14.2 Check Variable Values**

```python
price = 100
quantity = 5

print("Price:", price)
print("Quantity:", quantity)
```

Make sure variables contain the expected values.

### **14.3 Check Data Types**

```python
age = "20"

print(type(age))
```

This helps identify unexpected string, integer, or float values.

### **14.4 Test Small Sections**

Instead of debugging an entire application, isolate a small function.

```python
def multiply(a, b):
    return a * b


print(multiply(5, 4))
```

### **14.5 Reproduce the Error**

Try to find the exact input or condition that causes the problem.

If a function fails for `0`, `None`, or an empty string, test those values separately.

### **14.6 Fix the Root Cause**

Do not simply hide an error.

For example, avoid using a broad `except` block just to prevent an error message from appearing. Find out why the exception occurs and handle it appropriately.

# **15. Logging Instead of print()**

For larger applications, Python provides the built-in `logging` module.

Logging is more flexible than using `print()` for debugging.

Example:

```python
import logging

logging.basicConfig(level=logging.DEBUG)

name = "Mahfuz"
age = 20

logging.debug("Name: %s", name)
logging.info("Program started")
logging.warning("This is a warning")
logging.error("An error occurred")
```

**Output:**

```plaintext
DEBUG:root:Name: Mahfuz
INFO:root:Program started
WARNING:root:This is a warning
ERROR:root:An error occurred
```

### **15.1 Logging Levels**

| Level      | Purpose                            |
| ---------- | ---------------------------------- |
| `DEBUG`    | Detailed information for debugging |
| `INFO`     | General program information        |
| `WARNING`  | Something unexpected happened      |
| `ERROR`    | An operation failed                |
| `CRITICAL` | A serious problem occurred         |

### **15.2 Why Use Logging?**

- You can control which messages appear.
- You can save messages to a file.
- You can include timestamps.
- You can separate debugging information from normal output.

Example of saving logs to a file:

```python
import logging

logging.basicConfig(
    filename="app.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Application started")
logging.debug("Checking user information")
logging.error("Something went wrong")
```

This creates an `app.log` file containing the log messages.

# **16. Complete Practical Example: Testing and Debugging**

Let's create a simple student grading program.

### **Step 1: Write the Function**

```python
def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)

    return average


def get_grade(average):

    if average >= 80:
        return "A+"

    elif average >= 70:
        return "A"

    elif average >= 60:
        return "A-"

    elif average >= 50:
        return "B"

    else:
        return "F"
```

### **Step 2: Test the Functions**

```python
marks = [80, 90, 70]

average = calculate_average(marks)
grade = get_grade(average)

print("Average:", average)
print("Grade:", grade)
```

**Output:**

```plaintext
Average: 80.0
Grade: A+
```

### **Step 3: Find an Edge Case**

What happens if the marks list is empty?

```python
marks = []

average = calculate_average(marks)
```

**Error:**

```plaintext
ZeroDivisionError: division by zero
```

The problem is:

```python
average = total / len(marks)
```

When the list is empty, `len(marks)` is `0`.

### **Step 4: Fix the Function**

```python
def calculate_average(marks):

    if not marks:
        raise ValueError("Marks list cannot be empty.")

    total = sum(marks)
    average = total / len(marks)

    return average
```

### **Step 5: Test Again**

```python
def calculate_average(marks):

    if not marks:
        raise ValueError("Marks list cannot be empty.")

    return sum(marks) / len(marks)


def get_grade(average):

    if average >= 80:
        return "A+"

    elif average >= 70:
        return "A"

    elif average >= 60:
        return "A-"

    elif average >= 50:
        return "B"

    else:
        return "F"


assert calculate_average([80, 90, 70]) == 80
assert get_grade(80) == "A+"
assert get_grade(65) == "A-"

try:
    calculate_average([])

except ValueError as error:
    print("Handled:", error)

print("All checks completed.")
```

**Output:**

```plaintext
Handled: Marks list cannot be empty.
All checks completed.
```

**What did we learn from this example?**

1. We wrote functions to perform calculations.
2. We tested the normal input.
3. We discovered an edge case.
4. We identified the cause of the error.
5. We fixed the function using exception handling.
6. We tested the corrected code again.

# **17. Best Practices for Testing and Debugging**

1. Test your functions with different inputs.
2. Test normal inputs and edge cases.
3. Read the complete traceback when an error occurs.
4. Use meaningful variable and function names.
5. Avoid unnecessary broad `except` blocks.
6. Use `assert` for development checks.
7. Use `unittest` or `pytest` for organized testing.
8. Use breakpoints to inspect complex programs.
9. Use logging in larger applications.
10. Retest your code after fixing a bug.
11. Keep test files separate from application files when appropriate.
12. Test both expected results and expected exceptions.

# **18. Quick Revision**

| Concept       | Meaning                                   |
| ------------- | ----------------------------------------- |
| Testing       | Checking whether code works correctly     |
| Debugging     | Finding and fixing problems               |
| Syntax Error  | Incorrect Python syntax                   |
| Runtime Error | Error during execution                    |
| Logical Error | Code runs but produces the wrong result   |
| `print()`     | Displays values for debugging             |
| `assert`      | Checks whether a condition is true        |
| `try`         | Contains code that may raise an exception |
| `except`      | Handles an exception                      |
| `else`        | Runs when no exception occurs in `try`    |
| `finally`     | Runs whether an exception occurs or not   |
| `raise`       | Manually raises an exception              |
| `pdb`         | Built-in Python debugger                  |
| `unittest`    | Built-in testing framework                |
| `pytest`      | Third-party testing framework             |
| Breakpoint    | Pauses execution at a selected line       |
| Logging       | Records program events and errors         |
| Edge Case     | An unusual or boundary input              |

# **19. Practice Tasks**

Try these tasks yourself to understand testing and debugging properly.

### **Beginner**

- Write an `add()` function and test it using `assert`.
- Write a division function and handle division by zero.
- Create a program that handles invalid integer input.
- Create a function that checks whether a number is positive, negative, or zero.
- Find and fix three syntax errors in a sample program.

### **Intermediate**

- Create a calculator with exception handling.
- Test a function with normal and edge-case inputs.
- Write a student grading program and test its results.
- Create a separate `unittest` file for a calculator.
- Use `breakpoint()` to inspect variable values.

### **Advanced**

- Install and use `pytest` in a virtual environment.
- Write unit tests for a small project.
- Test functions that raise exceptions.
- Use logging to save errors into a file.
- Debug a program using VS Code's debugger.

**Final takeaway:** Testing helps you discover whether your code works correctly, while debugging helps you understand and fix problems. Both are essential skills for writing reliable Python programs.