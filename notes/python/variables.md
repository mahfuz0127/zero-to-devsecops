# **Python Variables (**`variables.md`**)**

## **1. Introduction to Variables**

A **variable** is a named storage location used to store data in a program.

Variables allow us to store information and reuse or modify it whenever needed.

**Example:**

```python
name = "Mahfuz"
age = 22
height = 5.8

print(name)
print(age)
print(height)
```

**Output:**

```plaintext
Mahfuz
22
5.8
```

**Working principle:**

1. `name`, `age`, and `height` are variable names.
2. `=` assigns a value to each variable.
3. Python stores the values in memory.
4. `print()` retrieves and displays the stored values.

## **2. Variable Declaration and Assignment**

Python does not require a separate variable declaration. A variable is created when you assign a value to it.

### **2.1 Variable Assignment**

```python
name = "Mahfuz"
age = 22
is_student = True
```

**Working principle:**

- `name`, `age`, and `is_student` are variables.
- `=` is the assignment operator.
- The value on the right is assigned to the variable on the left.

### **2.2 Multiple Variable Assignment**

You can assign multiple variables in one line.

```python
name, age, country = "Mahfuz", 22, "Bangladesh"

print(name)
print(age)
print(country)
```

**Output:**

```plaintext
Mahfuz
22
Bangladesh
```

**Working principle:**

Python assigns each value to its corresponding variable from left to right.

### **2.3 Assign the Same Value to Multiple Variables**

```python
a = b = c = 100

print(a)
print(b)
print(c)
```

**Output:**

```plaintext
100
100
100
```

**Working principle:**

All three variables receive the same assigned value.

### **2.4 Reassigning Variables**

You can change a variable's value at any time.

```python
age = 20
print(age)

age = 22
print(age)
```

**Output:**

```plaintext
20
22
```

**Working principle:**

The new assignment replaces the previous value associated with the variable name.

### **2.5 Dynamic Typing**

Python is dynamically typed. You can assign different data types to the same variable.

```python
data = 100
print(data)

data = "Python"
print(data)

data = True
print(data)
```

**Output:**

```plaintext
100
Python
True
```

**Working principle:**

Python determines the data type automatically when a value is assigned. The same variable name can later refer to a value of another type.

## **3. Variable Naming Rules**

Variable names are identifiers used to identify stored values.

### **3.1 Rules for Naming Variables**

1. A variable name must start with a letter or underscore (`_`).
2. It cannot start with a number.
3. It can contain letters, numbers, and underscores.
4. Spaces are not allowed.
5. Special characters such as `@`, `#`, `$`, and `%` are not allowed.
6. Variable names are case-sensitive.
7. Python keywords cannot be used as variable names.

**Valid variable names:**

```python
name = "Mahfuz"
age = 22
user_name = "mahfuz22"
_total = 500
student1 = "Rahim"
myAge = 22
```

**Invalid variable names:**

```python
# 1name = "Mahfuz"     # Starts with a number
# my name = "Mahfuz"   # Contains a space
# user-name = "Ali"    # Contains a hyphen
# class = "Python"     # Python keyword
```

### **3.2 Case-Sensitive Variables**

Python treats uppercase and lowercase letters as different names.

```python
name = "Mahfuz"
Name = "Rahim"
NAME = "Karim"

print(name)
print(Name)
print(NAME)
```

**Output:**

```plaintext
Mahfuz
Rahim
Karim
```

**Working principle:**

`name`, `Name`, and `NAME` are three different variables.

### **3.3 Variable Naming Convention**

Python commonly follows the `snake_case` naming convention.

```python
first_name = "Mahfuz"
last_name = "Ahmed"
total_price = 500
student_age = 22
```

**Good practices:**

- Use meaningful variable names.
- Use lowercase letters for normal variables.
- Separate words using underscores.
- Avoid unnecessary short names.
- Use uppercase names for constants by convention.

```python
PI = 3.14159
MAX_USERS = 100
```

*Note: Python does not enforce constants. Uppercase names simply indicate that a value should not normally be changed.*

## **4. Variable Data Types**

A data type defines the kind of value stored in a variable.

Python has several built-in data types.

### **4.1 Integer (**`int`**)**

Integers are whole numbers without decimal points.

```python
age = 22
year = 2026
temperature = -5

print(age)
print(type(age))
```

**Output:**

```plaintext
22
<class 'int'>
```

**Working principle:**

Python recognizes whole numbers as integers. Integers can be positive, negative, or zero.

### **4.2 Float (**`float`**)**

Floats are numbers containing decimal points.

```python
height = 5.8
price = 99.50
temperature = -2.5

print(height)
print(type(height))
```

**Output:**

```plaintext
5.8
<class 'float'>
```

**Working principle:**

Python recognizes numbers with decimal points as floating-point values.

### **4.3 String (**`str`**)**

Strings represent text or a sequence of characters.

```python
name = "Mahfuz"
language = 'Python'
message = """I am learning Python."""

print(name)
print(type(name))
```

**Output:**

```plaintext
Mahfuz
<class 'str'>
```

**Working principle:**

Text is enclosed in single, double, or triple quotation marks.

### **4.4 Boolean (**`bool`**)**

Boolean values represent two logical states: `True` and `False`.

```python
is_student = True
is_married = False

print(is_student)
print(type(is_student))
```

**Output:**

```plaintext
True
<class 'bool'>
```

**Working principle:**

Boolean values are commonly used in conditions and decision-making.

### **4.5 None (**`NoneType`**)**

`None` represents the absence of a value.

```python
result = None

print(result)
print(type(result))
```

**Output:**

```plaintext
None
<class 'NoneType'>
```

**Working principle:**

- `None` means no value is currently assigned.
- It is different from `0`, `False`, and an empty string.
- Python identifies its data type as `NoneType`.

### **4.6 List (**`list`**)**

A list stores multiple values in a single variable.

```python
languages = ["Python", "Java", "C++"]

print(languages)
print(type(languages))
```

**Output:**

```plaintext
['Python', 'Java', 'C++']
<class 'list'>
```

**Working principle:**

- Lists use square brackets `[]`.
- Items are separated by commas.
- Lists are ordered and mutable (changeable).

### **4.7 Tuple (**`tuple`**)**

A tuple stores multiple values that cannot be modified after creation.

```python
coordinates = (10, 20)

print(coordinates)
print(type(coordinates))
```

**Output:**

```plaintext
(10, 20)
<class 'tuple'>
```

**Working principle:**

Tuples use parentheses `()` and are immutable (unchangeable).

### **4.8 Dictionary (**`dict`**)**

A dictionary stores data in key-value pairs.

```python
student = {
    "name": "Mahfuz",
    "age": 22,
    "country": "Bangladesh"
}

print(student)
print(student["name"])
print(type(student))
```

**Output:**

```plaintext
{'name': 'Mahfuz', 'age': 22, 'country': 'Bangladesh'}
Mahfuz
<class 'dict'>
```

**Working principle:**

- Dictionaries use curly brackets `{}`.
- Every item contains a key and a value.
- A value can be accessed using its key.

### **4.9 Set (**`set`**)**

A set stores unique values without maintaining a guaranteed positional order.

```python
numbers = {10, 20, 30, 20}

print(numbers)
print(type(numbers))
```

**Output:**

```plaintext
{10, 20, 30}
<class 'set'>
```

**Working principle:**

Sets automatically remove duplicate values. They are useful when working with unique items.

### **4.10 Data Type Summary**

| Data type  | Example         | Description                   |
| ---------- | --------------- | ----------------------------- |
| `int`      | `age = 22`      | Whole number                  |
| `float`    | `price = 10.5`  | Decimal number                |
| `str`      | `name = "Ali"`  | Text                          |
| `bool`     | `active = True` | True or False                 |
| `NoneType` | `x = None`      | No value                      |
| `list`     | `[1, 2, 3]`     | Ordered, mutable collection   |
| `tuple`    | `(1, 2, 3)`     | Ordered, immutable collection |
| `dict`     | `{"age": 22}`   | Key-value collection          |
| `set`      | `{1, 2, 3}`     | Unique values                 |

## **5. Mathematical Operations with Variables**

Python supports mathematical calculations using variables.

### **5.1 Basic Mathematical Operations**

```python
a = 10
b = 5

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // 3)
print(a % 3)
print(a ** 2)
```

**Output:**

```plaintext
15
5
50
2.0
3
1
100
```

**Working principle:**

Python retrieves the values stored in `a` and `b`, performs the mathematical operation, and displays the result.

### **5.2 Mathematical Operations with Negative Numbers**

Negative numbers are numbers smaller than zero.

```python
a = -10
b = 5

print(a + b)
print(a - b)
print(a * b)
print(a / b)
```

**Output:**

```plaintext
-5
-15
-50
-2.0
```

**Working principle:**

Python follows normal mathematical rules when performing operations with negative numbers.

### **5.3 Working with Positive and Negative Numbers**

```python
a = -20
b = -10
c = 5

print(a + b)
print(a + c)
print(a * b)
print(a * c)
```

**Output:**

```plaintext
-30
-15
200
-100
```

**Important mathematical rules:**

| Operation           | Result   |
| ------------------- | -------- |
| Positive + Positive | Positive |
| Negative + Negative | Negative |
| Positive × Positive | Positive |
| Negative × Negative | Positive |
| Positive × Negative | Negative |
| Negative ÷ Negative | Positive |
| Positive ÷ Negative | Negative |

### **5.4 Order of Operations**

Python follows mathematical operator precedence.

```python
result = 10 + 5 * 2
print(result)

result = (10 + 5) * 2
print(result)
```

**Output:**

```plaintext
20
30
```

**Working principle:**

- Multiplication happens before addition.
- Parentheses have higher priority.
- Python calculates the expression according to operator precedence.

### **5.5 Assignment Operators**

Assignment operators are used to assign or update variable values.

```python
number = 10

number += 5
print(number)

number -= 3
print(number)

number *= 2
print(number)

number /= 4
print(number)
```

**Output:**

```plaintext
15
12
24
6.0
```

**Working principle:**

These operators perform an operation and assign the updated result back to the same variable.

| Operator | Equivalent   | Meaning                 |
| -------- | ------------ | ----------------------- |
| `=`      | `x = 10`     | Assign                  |
| `+=`     | `x = x + 5`  | Add and assign          |
| `-=`     | `x = x - 5`  | Subtract and assign     |
| `*=`     | `x = x * 5`  | Multiply and assign     |
| `/=`     | `x = x / 5`  | Divide and assign       |
| `//=`    | `x = x // 5` | Floor divide and assign |
| `%=`     | `x = x % 5`  | Remainder and assign    |
| `**=`    | `x = x ** 2` | Power and assign        |

## **6. Mathematical Operations with Strings**

Python allows some mathematical operators to work with strings.

### **6.1 String Concatenation (**`+`**)**

Concatenation means joining two or more strings.

```python
first_name = "Mahfuz"
last_name = "Ahmed"

full_name = first_name + " " + last_name

print(full_name)
```

**Output:**

```plaintext
Mahfuz Ahmed
```

**Working principle:**

The `+` operator joins strings together instead of performing numerical addition.

### **6.2 String Repetition (**`*`**)**

The multiplication operator repeats a string.

```python
name = "Python "

print(name * 3)
```

**Output:**

```plaintext
Python Python Python
```

**Working principle:**

The `*` operator repeats the string according to the specified integer.

### **6.3 Combining Strings and Numbers**

You cannot directly concatenate a string and an integer using `+`.

**Incorrect:**

```python
age = 22

# print("My age is " + age)
```

This produces a `TypeError` because Python cannot directly concatenate a string and an integer.

**Correct method 1: Using&#x20;**`str()`

```python
age = 22

print("My age is " + str(age))
```

**Correct method 2: Using f-string**

```python
age = 22

print(f"My age is {age}")
```

**Correct method 3: Using comma**

```python
age = 22

print("My age is", age)
```

**Output:**

```plaintext
My age is 22
```

**Working principle:**

- `str()` converts a number into a string.
- An f-string automatically converts values for display.
- A comma allows `print()` to display different data types together.

## **7. F-Strings (Formatted String Literals)**

An f-string is a convenient way to insert variables and expressions inside a string.

### **7.1 Basic f-String**

```python
name = "Mahfuz"
age = 22

print(f"My name is {name}")
print(f"I am {age} years old")
```

**Output:**

```plaintext
My name is Mahfuz
I am 22 years old
```

**Working principle:**

1. Put `f` before the quotation mark.
2. Write the variable inside curly brackets `{}`.
3. Python retrieves its value.
4. The value is inserted into the string.

### **7.2 Multiple Variables in f-String**

```python
name = "Mahfuz"
age = 22
country = "Bangladesh"

print(f"My name is {name}, I am {age} years old and I live in {country}.")
```

**Output:**

```plaintext
My name is Mahfuz, I am 22 years old and I live in Bangladesh.
```

### **7.3 Mathematical Operations in f-String**

```python
a = 10
b = 5

print(f"Addition: {a + b}")
print(f"Subtraction: {a - b}")
print(f"Multiplication: {a * b}")
```

**Output:**

```plaintext
Addition: 15
Subtraction: 5
Multiplication: 50
```

**Working principle:**

Python evaluates the expression inside `{}` before displaying the formatted string.

### **7.4 Formatting Decimal Numbers**

```python
price = 99.56789

print(f"Price: {price:.2f}")
print(f"Price: {price:.3f}")
```

**Output:**

```plaintext
Price: 99.57
Price: 99.568
```

**Working principle:**

- `.2f` displays two digits after the decimal point.
- `.3f` displays three digits after the decimal point.
- Python rounds the displayed value.

### **7.5 f-String with Expressions**

```python
health = 100
damage = 25

print(f"Remaining health: {health - damage}")
print(f"Total health: {health + damage}")
```

**Output:**

```plaintext
Remaining health: 75
Total health: 125
```

## **8. Comments in Python**

Comments are notes written inside code to explain what the code does.

Python ignores comments during normal execution.

### **8.1 Single-Line Comments**

Use `#` to write a single-line comment.

```python
# This is a comment

name = "Mahfuz"

print(name)  # Display the name
```

**Output:**

```plaintext
Mahfuz
```

**Working principle:**

Python ignores everything after `#` on that line, so comments do not affect program execution.

### **8.2 Multi-Line Comments**

Python does not have a dedicated multi-line comment symbol. You can use multiple `#` lines.

```python
# This program stores student information.
# It displays the name and age.
# It is an example of Python variables.

name = "Mahfuz"
age = 22

print(name, age)
```

### **8.3 Docstrings**

Triple quotation marks are commonly used for documentation strings (docstrings).

```python
"""
This program stores student information.
It displays the student's name and age.
"""

name = "Mahfuz"
age = 22

print(name, age)
```

**Working principle:**

A docstring documents a module, class, or function. Unlike a comment, it is a string object that Python can access through documentation attributes.

*Note: Triple-quoted strings are not technically comments.*

## **9. NoneType Variables**

A variable assigned `None` represents an absence of a value.

### **9.1 Creating a None Variable**

```python
name = None

print(name)
print(type(name))
```

**Output:**

```plaintext
None
<class 'NoneType'>
```

### **9.2 Changing None to Another Value**

```python
name = None

name = "Mahfuz"

print(name)
```

**Output:**

```plaintext
Mahfuz
```

**Working principle:**

A variable can initially have no value and receive an actual value later.

### **9.3 Checking None**

Use `is None` to check whether a variable contains `None`.

```python
result = None

if result is None:
    print("No result available")
else:
    print("Result found")
```

**Output:**

```plaintext
No result available
```

**Working principle:**

`is None` checks whether the variable refers to the special `None` object.

## **10. Type Conversion (Type Casting)**

Type conversion means changing a value from one data type to another.

### **10.1 Integer Conversion (**`int()`**)**

```python
number = "100"

converted_number = int(number)

print(converted_number)
print(type(converted_number))
```

**Output:**

```plaintext
100
<class 'int'>
```

### **10.2 Float Conversion (**`float()`**)**

```python
number = "10.5"

converted_number = float(number)

print(converted_number)
print(type(converted_number))
```

**Output:**

```plaintext
10.5
<class 'float'>
```

### **10.3 String Conversion (**`str()`**)**

```python
age = 22

converted_age = str(age)

print(converted_age)
print(type(converted_age))
```

**Output:**

```plaintext
22
<class 'str'>
```

### **10.4 Boolean Conversion (**`bool()`**)**

```python
print(bool(1))
print(bool(0))
print(bool(""))
print(bool("Python"))
```

**Output:**

```plaintext
True
False
False
True
```

**Working principle:**

Python converts values using built-in conversion functions.

| Function  | Converts to                      |
| --------- | -------------------------------- |
| `int()`   | Integer                          |
| `float()` | Float                            |
| `str()`   | String                           |
| `bool()`  | Boolean                          |
| `list()`  | List                             |
| `tuple()` | Tuple                            |
| `set()`   | Set                              |
| `dict()`  | Dictionary (from suitable input) |

## **11. Getting Variable Information**

Python provides built-in functions to inspect variables.

### **11.1 Using&#x20;**`type()`

Checks the data type.

```python
name = "Mahfuz"
age = 22

print(type(name))
print(type(age))
```

### **11.2 Using&#x20;**`id()`

Returns the identity of an object.

```python
name = "Mahfuz"

print(id(name))
```

**Working principle:**

`id()` returns an integer representing an object's identity during its lifetime. It is not a memory address you should rely on.

### **11.3 Using&#x20;**`isinstance()`

Checks whether a value belongs to a particular data type or class.

```python
age = 22

print(isinstance(age, int))
print(isinstance(age, str))
```

**Output:**

```plaintext
True
False
```

## **12. Variable Scope (Introduction)**

Scope determines where a variable can be accessed in a program.

### **12.1 Global Variable**

A global variable is created outside a function.

```python
name = "Mahfuz"

def show_name():
    print(name)

show_name()
```

**Output:**

```plaintext
Mahfuz
```

### **12.2 Local Variable**

A local variable is created inside a function.

```python
def show_name():
    name = "Mahfuz"
    print(name)

show_name()
```

**Output:**

```plaintext
Mahfuz
```

**Working principle:**

- Global variables can generally be accessed throughout the module.
- Local variables are accessible within the function where they are defined.
- A function can read a global variable, but assigning to a global variable inside a function requires the `global` keyword if you intend to reassign the global name.

## **13. Deleting Variables**

Python provides the `del` keyword to delete a variable name.

```python
name = "Mahfuz"

print(name)

del name

# print(name)  # NameError: name is not defined
```

**Working principle:**

`del` removes the variable name binding. If no other references to the object remain, Python can reclaim the object's memory.

## **14. Complete Example: Variables in Practice**

This example combines variables, data types, calculations, comments, and f-strings.

```python
# Student information
name = "Mahfuz"
age = 22
country = "Bangladesh"

# Academic information
subject = "Python"
study_hours = 5

# Mathematical calculations
next_age = age + 1
total_hours = study_hours * 7

# None variable
result = None

# Display information
print("=" * 35)

print("STUDENT INFORMATION")

print("=" * 35)

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Country: {country}")

print("-" * 35)

print(f"Subject: {subject}")
print(f"Daily study: {study_hours} hours")
print(f"Weekly study: {total_hours} hours")

print("-" * 35)

print(f"Next year age: {next_age}")
print(f"Result: {result}")

print("=" * 35)
```

**Working principle:**

1. Variables store student information.
2. Different data types store different kinds of values.
3. Mathematical operators calculate new values.
4. Comments explain different sections.
5. f-strings insert variables into text.
6. `print()` displays the final information.

## **15. Important Things to Remember**

| Concept        | Meaning                            |
| -------------- | ---------------------------------- |
| Variable       | Named reference to a stored object |
| `=`            | Assignment operator                |
| `int`          | Whole number                       |
| `float`        | Decimal number                     |
| `str`          | Text                               |
| `bool`         | True or False                      |
| `None`         | Absence of a value                 |
| `list`         | Mutable collection                 |
| `tuple`        | Immutable collection               |
| `dict`         | Key-value collection               |
| `set`          | Collection of unique values        |
| `+`            | Addition / string concatenation    |
| `*`            | Multiplication / string repetition |
| `+=`           | Add and assign                     |
| `f""`          | Formatted string                   |
| `#`            | Single-line comment                |
| `type()`       | Check data type                    |
| `id()`         | Object identity                    |
| `isinstance()` | Check object type                  |
| `int()`        | Convert to integer                 |
| `str()`        | Convert to string                  |
| `del`          | Delete variable name               |
| `is None`      | Check for None                     |

## **16. Practice Tasks**

Try these exercises yourself without copying the complete examples.

- Create variables for your name, age, and country.
- Assign three variables in one line.
- Assign the same value to three variables.
- Change a variable's value and print it again.
- Create one variable for each basic data type: `int`, `float`, `str`, `bool`, and `None`.
- Perform addition, subtraction, multiplication, and division using variables.
- Create positive and negative number calculations.
- Join your first and last name using string concatenation.
- Repeat your name three times using `*`.
- Convert an integer into a string using `str()`.
- Print your personal information using f-strings.
- Display a price with two decimal places.
- Write single-line and multi-line comments.
- Check variable types using `type()`.
- Create a variable with `None` and later assign it a value.
- Create a simple student information program using everything you learned.

**Main takeaway:** Variables allow Python programs to store, organize, calculate, and reuse information. Understanding variable naming, data types, assignment, mathematical operations, strings, and f-strings is essential before moving into conditions, loops, and functions.