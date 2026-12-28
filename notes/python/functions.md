# **Python Functions (**`functions.md`**)**

## **1. Introduction to Functions**

A **function** is a reusable block of code that performs a specific task.

Instead of writing the same code repeatedly, we can create a function once and call it whenever needed.

**Example:**

```python
def greet():
    print("Hello, World!")

greet()
```

**Output:**

```plaintext
Hello, World!
```

**Working principle:**

1. `def` defines a new function.
2. `greet` is the function name.
3. `()` contains parameters (empty in this example).
4. `:` marks the beginning of the function body.
5. Indented code belongs to the function.
6. `greet()` calls the function and executes its code.

**Important:** Defining a function does not execute its body. The function runs when it is called.

## **2. Why Do We Use Functions?**

Functions help us:

- Reuse code without writing it repeatedly.
- Organize large programs into smaller parts.
- Reduce code duplication.
- Make programs easier to understand.
- Make debugging and maintenance easier.
- Divide complex problems into smaller tasks.

**Without a function:**

```python
print("Hello Mahfuz")
print("Welcome to Python")

print("Hello Rahim")
print("Welcome to Python")

print("Hello Karim")
print("Welcome to Python")
```

**With a function:**

```python
def welcome(name):
    print(f"Hello {name}")
    print("Welcome to Python")

welcome("Mahfuz")
welcome("Rahim")
welcome("Karim")
```

**Output:**

```plaintext
Hello Mahfuz
Welcome to Python
Hello Rahim
Welcome to Python
Hello Karim
Welcome to Python
```

**Working principle:**

Instead of repeating the welcome messages, we define the function once and pass different names whenever we call it.

## **3. Function Syntax**

The basic structure of a Python function:

```python
def function_name(parameters):
    # Function body
    statements

function_name(arguments)
```

**Parts of a function:**

| Part            | Meaning                           |
| --------------- | --------------------------------- |
| `def`           | Keyword used to define a function |
| `function_name` | Name of the function              |
| `()`            | Contains parameters               |
| `:`             | Starts the function body          |
| Indentation     | Defines the function body         |
| Statements      | Instructions inside the function  |
| `return`        | Sends a result back               |
| Function call   | Executes the function             |

## **4. Creating and Calling Functions**

### **4.1 Function Without Parameters**

A function can work without receiving any information.

```python
def say_hello():
    print("Hello!")
    print("I am learning Python.")

say_hello()
```

**Output:**

```plaintext
Hello!
I am learning Python.
```

**Working principle:**

- `say_hello()` is defined without parameters.
- When called, Python executes all statements inside it.
- The function can be called multiple times.

```python
def say_hello():
    print("Hello!")

say_hello()
say_hello()
say_hello()
```

**Output:**

```plaintext
Hello!
Hello!
Hello!
```

### **4.2 Function With Parameters**

Parameters allow a function to receive information.

```python
def greet(name):
    print(f"Hello {name}")

greet("Mahfuz")
greet("Rahim")
```

**Output:**

```plaintext
Hello Mahfuz
Hello Rahim
```

**Working principle:**

1. `name` is the parameter.
2. `"Mahfuz"` is the argument passed during the first call.
3. Python assigns the argument to the parameter.
4. The function uses the received value.

### **4.3 Function With Multiple Parameters**

A function can receive multiple values.

```python
def student_info(name, age, country):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Country: {country}")

student_info("Mahfuz", 22, "Bangladesh")
```

**Output:**

```plaintext
Name: Mahfuz
Age: 22
Country: Bangladesh
```

**Working principle:**

Python matches the arguments with parameters according to their position.

### **4.4 Function With Mathematical Operations**

Functions can perform calculations.

```python
def add(a, b):
    print(a + b)

add(10, 5)
add(20, 30)
```

**Output:**

```plaintext
15
50
```

**Working principle:**

- `a` and `b` receive numerical arguments.
- The function adds the values.
- `print()` displays the result.

## **5. Parameters and Arguments**

Parameters and arguments are related, but they are not the same.

- **Parameter:** A variable listed in a function definition.
- **Argument:** The actual value passed to a function when it is called.

```python
def greet(name):       # name is a parameter
    print(name)

greet("Mahfuz")        # "Mahfuz" is an argument
```

### **5.1 Positional Arguments**

Values are passed according to their position.

```python
def student(name, age):
    print(f"Name: {name}")
    print(f"Age: {age}")

student("Mahfuz", 22)
```

**Output:**

```plaintext
Name: Mahfuz
Age: 22
```

**Working principle:**

The first argument goes to the first parameter, and the second argument goes to the second parameter.

### **5.2 Keyword Arguments**

Values are passed using parameter names.

```python
def student(name, age):
    print(f"Name: {name}")
    print(f"Age: {age}")

student(age=22, name="Mahfuz")
```

**Output:**

```plaintext
Name: Mahfuz
Age: 22
```

**Working principle:**

Python matches each argument with the parameter name, so the order does not matter.

### **5.3 Default Arguments**

A default argument provides a value when the caller does not supply one.

```python
def greet(name="Guest"):
    print(f"Hello {name}")

greet()
greet("Mahfuz")
```

**Output:**

```plaintext
Hello Guest
Hello Mahfuz
```

**Working principle:**

- `"Guest"` is the default value.
- If no argument is supplied, Python uses `"Guest"`.
- If an argument is supplied, the provided value is used.

**Important:** Parameters with default values must come after parameters without default values.

```python
def student(name, age=18):
    print(name, age)

student("Mahfuz")
student("Rahim", 22)
```

### **5.4 Arbitrary Positional Arguments (**`*args`**)**

`*args` allows a function to receive any number of positional arguments.

```python
def add_numbers(*numbers):
    print(numbers)

add_numbers(10, 20, 30)
add_numbers(5, 10, 15, 20, 25)
```

**Output:**

```plaintext
(10, 20, 30)
(5, 10, 15, 20, 25)
```

**Working principle:**

- `*args` collects extra positional arguments.
- Python stores them in a tuple.
- You can loop through the tuple or perform calculations.

**Example:**

```python
def add_numbers(*numbers):
    total = 0

    for number in numbers:
        total += number

    print(f"Total: {total}")

add_numbers(10, 20, 30, 40)
```

**Output:**

```plaintext
Total: 100
```

### **5.5 Arbitrary Keyword Arguments (**`**kwargs`**)**

`**kwargs` allows a function to receive any number of keyword arguments.

```python
def student_info(**details):
    print(details)

student_info(name="Mahfuz", age=22, country="Bangladesh")
```

**Output:**

```plaintext
{'name': 'Mahfuz', 'age': 22, 'country': 'Bangladesh'}
```

**Working principle:**

- `**kwargs` collects extra keyword arguments.
- Python stores them in a dictionary.
- Each argument has a key and a value.

**Example:**

```python
def student_info(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

student_info(name="Mahfuz", age=22, country="Bangladesh")
```

**Output:**

```plaintext
name: Mahfuz
age: 22
country: Bangladesh
```

### **5.6 Combining Different Parameters**

You can combine normal parameters, default parameters, `*args`, and `**kwargs`.

```python
def student(name, age=18, *subjects, **details):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Subjects: {subjects}")
    print(f"Details: {details}")

student(
    "Mahfuz",
    22,
    "Python",
    "Linux",
    country="Bangladesh",
    level="Beginner"
)
```

**Output:**

```plaintext
Name: Mahfuz
Age: 22
Subjects: ('Python', 'Linux')
Details: {'country': 'Bangladesh', 'level': 'Beginner'}
```

**Working principle:**

Python assigns the arguments in this order:

1. Normal positional and keyword parameters.
2. Extra positional arguments to `*args`.
3. Extra keyword arguments to `**kwargs`.

## **6. The&#x20;**`return`**&#x20;Statement**

The `return` statement sends a value from a function back to the place where the function was called.

### **6.1 Function Using&#x20;**`return`

```python
def add(a, b):
    return a + b

result = add(10, 5)

print(result)
```

**Output:**

```plaintext
15
```

**Working principle:**

1. The function receives `10` and `5`.
2. Python calculates their sum.
3. `return` sends the result back.
4. The returned value is stored in `result`.
5. `print()` displays the result.

### **6.2 Difference Between&#x20;**`print()`**&#x20;and&#x20;**`return`

**Using&#x20;**`print()`**:**

```python
def add(a, b):
    print(a + b)

result = add(10, 5)

print(result)
```

**Output:**

```plaintext
15
None
```

**Using&#x20;**`return`**:**

```python
def add(a, b):
    return a + b

result = add(10, 5)

print(result)
```

**Output:**

```plaintext
15
```

**Main differences:**

| `print()`                                | `return`                          |
| ---------------------------------------- | --------------------------------- |
| Displays information                     | Sends a value back                |
| Does not return the displayed value      | Returns a value                   |
| Useful for output                        | Useful for calculations and reuse |
| Does not automatically stop the function | Immediately exits the function    |

### **6.3 Returning Multiple Values**

A function can return multiple values.

```python
def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication

result = calculate(10, 5)

print(result)
```

**Output:**

```plaintext
(15, 5, 50)
```

**Working principle:**

Python packs multiple returned values into a tuple.

You can also unpack them:

```python
def calculate(a, b):
    return a + b, a - b, a * b

add, sub, mul = calculate(10, 5)

print(add)
print(sub)
print(mul)
```

**Output:**

```plaintext
15
5
50
```

### **6.4 Function Without a Return Statement**

If a function does not explicitly return a value, Python automatically returns `None`.

```python
def greet():
    print("Hello Mahfuz")

result = greet()

print(result)
```

**Output:**

```plaintext
Hello Mahfuz
None
```

### **6.5 Early Return**

A function can stop executing when it reaches a `return` statement.

```python
def check_age(age):
    if age < 18:
        return "Not eligible"

    return "Eligible"

print(check_age(16))
print(check_age(22))
```

**Output:**

```plaintext
Not eligible
Eligible
```

**Working principle:**

When Python executes `return`, the function immediately ends and sends the specified value back.

## **7. Local and Global Variables in Functions**

Variable scope determines where a variable can be accessed.

### **7.1 Local Variables**

A local variable is created inside a function and normally can only be accessed inside that function.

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

The variable `name` belongs to the function's local scope.

### **7.2 Global Variables**

A global variable is created outside a function.

```python
name = "Mahfuz"

def show_name():
    print(name)

show_name()
print(name)
```

**Output:**

```plaintext
Mahfuz
Mahfuz
```

**Working principle:**

The function can read the global variable because it is accessible from the module's scope.

### **7.3 Using the&#x20;**`global`**&#x20;Keyword**

The `global` keyword allows a function to reassign a global variable.

```python
health = 100

def take_damage():
    global health
    health -= 20

take_damage()

print(health)
```

**Output:**

```plaintext
80
```

**Working principle:**

- `health` is created outside the function.
- `global health` tells Python to use the global variable.
- `health -= 20` updates its value.

### **7.4 Using the&#x20;**`nonlocal`**&#x20;Keyword**

The `nonlocal` keyword allows an inner function to modify a variable in its nearest enclosing function scope.

```python
def outer():
    score = 10

    def inner():
        nonlocal score
        score += 5

    inner()
    print(score)

outer()
```

**Output:**

```plaintext
15
```

**Working principle:**

- `score` belongs to the outer function.
- The inner function uses `nonlocal` to access and modify it.
- The updated value is printed by the outer function.

## **8. Function With Conditions**

Functions can contain `if`, `elif`, and `else` statements.

```python
def check_number(number):
    if number > 0:
        return "Positive"

    elif number < 0:
        return "Negative"

    else:
        return "Zero"

print(check_number(10))
print(check_number(-5))
print(check_number(0))
```

**Output:**

```plaintext
Positive
Negative
Zero
```

**Working principle:**

1. The function receives a number.
2. Python checks the conditions.
3. The matching condition executes.
4. `return` sends the result back.

## **9. Function With Loops**

Functions can also contain loops.

### **9.1 Using a&#x20;**`for`**&#x20;Loop**

```python
def print_numbers(limit):
    for number in range(1, limit + 1):
        print(number)

print_numbers(5)
```

**Output:**

```plaintext
1
2
3
4
5
```

**Working principle:**

The function receives a limit and uses a `for` loop to print numbers from 1 to that limit.

### **9.2 Using a&#x20;**`while`**&#x20;Loop**

```python
def countdown(number):
    while number > 0:
        print(number)
        number -= 1

    print("Done!")

countdown(5)
```

**Output:**

```plaintext
5
4
3
2
1
Done!
```

## **10. Lambda Functions**

A lambda function is a small anonymous function written in a single expression.

**Syntax:**

```python
lambda arguments: expression
```

### **10.1 Basic Lambda Function**

```python
add = lambda a, b: a + b

print(add(10, 5))
```

**Output:**

```plaintext
15
```

**Working principle:**

- `lambda` creates an anonymous function.
- `a` and `b` are parameters.
- The expression after `:` is evaluated and returned automatically.
- The function is assigned to the variable `add`.

### **10.2 Lambda With One Parameter**

```python
square = lambda number: number ** 2

print(square(5))
```

**Output:**

```plaintext
25
```

### **10.3 Lambda With Multiple Parameters**

```python
calculate = lambda a, b: a * b

print(calculate(5, 4))
```

**Output:**

```plaintext
20
```

### **10.4 Normal Function vs Lambda**

**Normal function:**

```python
def square(number):
    return number ** 2

print(square(5))
```

**Lambda function:**

```python
square = lambda number: number ** 2

print(square(5))
```

Both produce:

```plaintext
25
```

**Remember:** Lambda functions are useful for short expressions. Use normal functions when you need multiple statements or more complex logic.

## **11. Recursive Functions**

A recursive function is a function that calls itself.

### **11.1 Basic Recursion**

```python
def countdown(number):
    if number == 0:
        print("Done!")
        return

    print(number)
    countdown(number - 1)

countdown(5)
```

**Output:**

```plaintext
5
4
3
2
1
Done!
```

**Working principle:**

1. The function receives a number.
2. It checks whether the number is zero.
3. If not, it prints the number.
4. It calls itself with a smaller number.
5. When the number reaches zero, the base condition stops recursion.

**Important:** Every recursive function needs a stopping condition, called the base case. Without one, recursion can continue until Python raises a `RecursionError`.

### **11.2 Factorial Using Recursion**

Factorial means multiplying a positive integer by all smaller positive integers.

For example:

\\[ 5! = 5 \times 4 \times 3 \times 2 \times 1 = 120 \\]

```python
def factorial(number):
    if number == 0 or number == 1:
        return 1

    return number * factorial(number - 1)

print(factorial(5))
```

**Output:**

```plaintext
120
```

**Working principle:**

- `factorial(5)` calls `factorial(4)`.
- `factorial(4)` calls `factorial(3)`.
- This continues until `factorial(1)`.
- The function then returns the multiplied results.

## **12. Built-in and User-Defined Functions**

Python functions can be divided into two major categories.

### **12.1 Built-in Functions**

Built-in functions are already provided by Python.

Examples:

```python
numbers = [10, 20, 30, 40]

print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(type(numbers))
print(abs(-50))
print(round(3.14159, 2))
```

**Output:**

```plaintext
4
40
10
100
<class 'list'>
50
3.14
```

**Common built-in functions:**

| Function      | Purpose                             |
| ------------- | ----------------------------------- |
| `print()`     | Display information                 |
| `input()`     | Receive user input                  |
| `len()`       | Count items                         |
| `type()`      | Check data type                     |
| `int()`       | Convert to integer                  |
| `float()`     | Convert to float                    |
| `str()`       | Convert to string                   |
| `max()`       | Find maximum value                  |
| `min()`       | Find minimum value                  |
| `sum()`       | Calculate total                     |
| `abs()`       | Absolute value                      |
| `round()`     | Round a number                      |
| `range()`     | Generate a sequence of integers     |
| `sorted()`    | Return a sorted list                |
| `enumerate()` | Get index and value while iterating |
| `zip()`       | Combine iterables                   |

### **12.2 User-Defined Functions**

User-defined functions are functions created by programmers using `def` or `lambda`.

```python
def calculate_area(length, width):
    return length * width

area = calculate_area(10, 5)

print(area)
```

**Output:**

```plaintext
50
```

**Working principle:**

The programmer defines the function's logic and calls it whenever the task is required.

## **13. Functions With User Input**

The `input()` function allows users to provide information to a program.

```python
def greet(name):
    print(f"Hello {name}!")

user_name = input("Enter your name: ")

greet(user_name)
```

**Example input:**

```plaintext
Enter your name: Mahfuz
```

**Output:**

```plaintext
Hello Mahfuz!
```

**Working principle:**

1. `input()` receives text from the user.
2. The entered text is stored in `user_name`.
3. The variable is passed as an argument.
4. The function receives it through the `name` parameter.
5. The function displays the greeting.

### **13.1 User Input With Mathematical Operations**

Remember that `input()` returns a string by default. Convert it before performing numerical calculations.

```python
def add(a, b):
    return a + b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = add(num1, num2)

print(f"Result: {result}")
```

**Example input:**

```plaintext
Enter first number: 10
Enter second number: 20
```

**Output:**

```plaintext
Result: 30
```

## **14. Function Documentation (Docstrings)**

A docstring describes what a function does.

```python
def add(a, b):
    """Return the sum of two numbers."""
    return a + b

print(add(10, 5))
print(add.__doc__)
```

**Output:**

```plaintext
15
Return the sum of two numbers.
```

**Working principle:**

- A docstring is placed immediately after the function definition.
- It is usually written using triple quotation marks.
- Python stores it in the function's `__doc__` attribute.
- It helps other developers understand the function.

## **15. Type Hints in Functions**

Type hints indicate the expected types of parameters and return values.

```python
def add(a: int, b: int) -> int:
    return a + b

result = add(10, 5)

print(result)
```

**Output:**

```plaintext
15
```

**Working principle:**

- `a: int` suggests that `a` should be an integer.
- `b: int` suggests that `b` should be an integer.
- `-> int` indicates the expected return type.

**Important:** Type hints do not automatically enforce types at runtime. They help developers and static type-checking tools understand the code.

## **16. Function as an Argument**

Python allows us to pass one function into another function.

```python
def square(number):
    return number ** 2

def calculate(function, number):
    return function(number)

result = calculate(square, 5)

print(result)
```

**Output:**

```plaintext
25
```

**Working principle:**

1. `square` is defined as a function.
2. `calculate` receives a function as its first argument.
3. `calculate` calls that function using the supplied number.
4. The result is returned.

Functions can be assigned to variables, passed as arguments, and returned from other functions. This makes them *first-class objects* in Python.

## **17. Nested Functions**

A nested function is a function defined inside another function.

```python
def outer():
    print("This is the outer function.")

    def inner():
        print("This is the inner function.")

    inner()

outer()
```

**Output:**

```plaintext
This is the outer function.
This is the inner function.
```

**Working principle:**

- `outer()` is the main function.
- `inner()` is defined inside `outer()`.
- The inner function is called from the outer function.
- The inner function is normally accessible only within the outer function's scope.

## **18. Function Execution Order**

Python executes function definitions and calls according to the order of the program.

```python
def first():
    print("First function")

def second():
    print("Second function")

def third():
    print("Third function")

first()
third()
second()
```

**Output:**

```plaintext
First function
Third function
Second function
```

**Working principle:**

Python executes the functions in the order they are called, not necessarily the order in which they were defined.

## **19. Common Function Errors**

### **19.1 Calling a Function Without Parentheses**

```python
def greet():
    print("Hello")

greet
```

**Result:** Nothing is printed.

**Reason:** Writing `greet` refers to the function object. Writing `greet()` calls it.

### **19.2 Missing Arguments**

```python
def greet(name):
    print(f"Hello {name}")

# greet()
```

**Error:** `TypeError`

**Reason:** The function requires one argument, but none was provided.

### **19.3 Incorrect Number of Arguments**

```python
def add(a, b):
    return a + b

# add(10)
```

**Error:** `TypeError`

**Reason:** The function expects two arguments, but only one was supplied.

### **19.4 Incorrect Indentation**

```python
def greet():
print("Hello")
```

**Error:** `IndentationError`

**Correct:**

```python
def greet():
    print("Hello")
```

### **19.5 Using a Variable Outside Its Scope**

```python
def show():
    name = "Mahfuz"

# print(name)
```

**Error:** `NameError`

**Reason:** The local variable `name` is not accessible outside the function.

### **19.6 Forgetting to Return a Value**

```python
def add(a, b):
    result = a + b

answer = add(10, 5)

print(answer)
```

**Output:**

```plaintext
None
```

**Reason:** The function calculates the result but does not return it.

**Correct:**

```python
def add(a, b):
    result = a + b
    return result

answer = add(10, 5)

print(answer)
```

**Output:**

```plaintext
15
```

## **20. Complete Practical Example**

This example combines parameters, arguments, return values, variables, mathematical operations, and f-strings.

```python
# Function to calculate player health

def get_max_health(modifier, level):
    return modifier * level


# Player information

player_name = "Mahfuz"
player_level = 10
health_modifier = 5


# Function call

max_health = get_max_health(health_modifier, player_level)


# Display information

print("=" * 35)

print("PLAYER INFORMATION")

print("=" * 35)

print(f"Player Name: {player_name}")
print(f"Player Level: {player_level}")
print(f"Health Modifier: {health_modifier}")

print("-" * 35)

print(f"Maximum Health: {max_health}")

print("=" * 35)
```

**Output:**

```plaintext
===================================
PLAYER INFORMATION
===================================
Player Name: Mahfuz
Player Level: 10
Health Modifier: 5
-----------------------------------
Maximum Health: 50
===================================
```

**Working principle:**

1. `get_max_health()` is a user-defined function.
2. It accepts two parameters: `modifier` and `level`.
3. The function multiplies both values.
4. `return` sends the calculated health back.
5. `max_health` stores the returned result.
6. f-strings display the player information.

## **21. Important Things to Remember**

| Concept             | Meaning                                      |
| ------------------- | -------------------------------------------- |
| `def`               | Define a function                            |
| `()`                | Function parameters or arguments             |
| Function call       | Execute a function                           |
| Parameter           | Variable in function definition              |
| Argument            | Value passed during function call            |
| `return`            | Send a value back                            |
| `print()`           | Display information                          |
| `*args`             | Collect positional arguments                 |
| `**kwargs`          | Collect keyword arguments                    |
| Default parameter   | Use a value when no argument is supplied     |
| Positional argument | Pass values according to position            |
| Keyword argument    | Pass values using parameter names            |
| Local variable      | Variable inside a function                   |
| Global variable     | Variable outside functions                   |
| `global`            | Reassign a global variable inside a function |
| `nonlocal`          | Reassign an enclosing function's variable    |
| `lambda`            | Create an anonymous function                 |
| Recursion           | Function calls itself                        |
| Nested function     | Function inside another function             |
| Docstring           | Function documentation                       |
| Type hint           | Indicates expected data types                |

## **22. Practice Tasks**

Try these exercises yourself without copying the complete examples.

**Beginner level**

- Create a function that prints your name.
- Create a function that greets a user.
- Create a function with two parameters.
- Create a function that adds two numbers.
- Create a function that subtracts two numbers.
- Create a function that returns your age.
- Create a function with a default parameter.
- Create a function that prints your student information.

**Intermediate level**

- Create a calculator function for addition, subtraction, multiplication, and division.
- Create a function that checks positive, negative, or zero.
- Create a function that checks whether a number is even or odd.
- Create a function that calculates the square of a number.
- Create a function that calculates the area of a rectangle.
- Create a function using `*args` to calculate the total of multiple numbers.
- Create a function using `**kwargs` to display student details.
- Create a function that returns multiple values.
- Create a function that accepts user input and calculates the result.
- Create a function that calculates maximum player health using modifier and level.

**Advanced beginner level**

- Create a lambda function to multiply two numbers.
- Create a recursive countdown function.
- Calculate factorial using recursion.
- Create a nested function.
- Create a function that accepts another function as an argument.
- Create a function with type hints and a docstring.
- Create a program combining functions, conditions, and loops.

## **23. Final Summary**

Functions are one of the most important parts of Python programming.

The main things to understand are:

1. **Define:** Use `def` to create a function.
2. **Call:** Use the function name with parentheses to execute it.
3. **Parameters:** Receive information inside a function.
4. **Arguments:** Send information when calling a function.
5. **Return:** Send calculated results back.
6. **Scope:** Understand where variables can be accessed.
7. **Reuse:** Use functions to avoid repeating code.
8. **Advanced concepts:** Learn lambda, recursion, nested functions, and `*args` / `**kwargs`.

**Main takeaway:** A function takes input, performs a task, and can return output. Learning functions helps you move from writing individual Python statements to building organized, reusable programs.