# **Python Scope (**`scope.md`**)**

## **1. Introduction to Scope**

**Scope** refers to the region of a Python program where a variable, function, or object can be accessed.

In simple words, scope determines **where a variable can be used and where it cannot be used.**

Python has four main types of variable scope:

1. Local Scope
2. Enclosing Scope
3. Global Scope
4. Built-in Scope

These scopes follow the **LEGB rule**, which determines the order Python uses to search for a variable.

## **2. Understanding Variable Scope**

Before learning the different types of scope, understand this example:

```python
name = "Mahfuz"

def greet():
    print(name)

greet()
print(name)
```

**Output:**

```plaintext
Mahfuz
Mahfuz
```

**Working principle:**

1. `name` is created outside the function.
2. Therefore, it belongs to the global scope.
3. The `greet()` function can access the global variable.
4. The variable can also be accessed outside the function.

Now consider another example:

```python
def greet():
    name = "Mahfuz"
    print(name)

greet()

# print(name)
```

**Output:**

```plaintext
Mahfuz
```

If we remove the comment from `print(name)`, Python raises a `NameError`.

**Working principle:**

- `name` is created inside `greet()`.
- Therefore, it belongs to the local scope.
- It can be accessed inside the function.
- It cannot normally be accessed outside the function.

## **3. Local Scope**

A **local variable** is a variable created inside a function.

It can normally be accessed only within that function.

### **3.1 Basic Local Scope**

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

1. `show_name()` is defined.
2. `name` is created inside the function.
3. `print()` accesses the local variable.
4. Calling `show_name()` executes the function.

### **3.2 Local Variable Cannot Be Accessed Outside**

```python
def show_name():
    name = "Mahfuz"
    print(name)

show_name()

# print(name)
```

**Output:**

```plaintext
Mahfuz
```

If `print(name)` is executed outside the function, Python raises:

```plaintext
NameError: name 'name' is not defined
```

**Working principle:**

The variable `name` belongs to the function's local scope. The global scope cannot directly access it.

### **3.3 Multiple Functions Have Different Local Scopes**

```python
def first():
    name = "Mahfuz"
    print(name)

def second():
    name = "Rahim"
    print(name)

first()
second()
```

**Output:**

```plaintext
Mahfuz
Rahim
```

**Working principle:**

- `first()` has its own local variable `name`.
- `second()` has another local variable `name`.
- Both variables are independent.
- Changing one does not change the other.

### **3.4 Local Variable With Parameters**

Function parameters are also local variables.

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

- `name` is a parameter.
- When the function is called, the argument is assigned to `name`.
- The parameter can be accessed inside the function.

### **3.5 Local Variable Lifetime**

A local variable belongs to a function call.

```python
def calculate():
    number = 10
    number += 5
    print(number)

calculate()
calculate()
```

**Output:**

```plaintext
15
15
```

**Working principle:**

Each function call creates a new local execution environment. The variable starts with `10` on each call, so the result is always `15`.

_Note: Python manages object memory automatically. A local variable's name stops being accessible when its function call ends, but the object may remain alive if another reference still exists._

## **4. Global Scope**

A **global variable** is created outside all functions, usually at the top level of a Python module.

It can be accessed from different functions within that module.

### **4.1 Basic Global Scope**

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

1. `name` is created outside the function.
2. It belongs to the global scope.
3. `show_name()` can read the global variable.
4. The global scope can also access it directly.

### **4.2 Accessing Global Variables Inside Functions**

```python
player_health = 100

def show_health():
    print(f"Player health: {player_health}")

def show_status():
    print(f"Current health: {player_health}")

show_health()
show_status()
```

**Output:**

```plaintext
Player health: 100
Current health: 100
```

**Working principle:**

Both functions can read the same global variable because it is available in the module's global scope.

### **4.3 Changing a Global Variable Using&#x20;**`global`

If you want to reassign a global variable inside a function, use the `global` keyword.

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

1. `health` is created in global scope.
2. `global health` tells Python to use the global name.
3. `health -= 20` updates the global variable.
4. The updated value is displayed outside the function.

### **4.4 Without the&#x20;**`global`**&#x20;Keyword**

Consider this example:

```python
health = 100

def take_damage():
    health = 50
    print(health)

take_damage()

print(health)
```

**Output:**

```plaintext
50
100
```

**Working principle:**

- Python creates a new local variable named `health`.
- The local variable receives `50`.
- The global variable remains `100`.
- Both variables have the same name but belong to different scopes.

### **4.5 Global and Local Variables With the Same Name**

```python
name = "Mahfuz"

def show_name():
    name = "Rahim"
    print("Local:", name)

show_name()

print("Global:", name)
```

**Output:**

```plaintext
Local: Rahim
Global: Mahfuz
```

**Working principle:**

When Python finds a local variable with the same name as a global variable, the local variable is used inside that function.

This is called **variable shadowing**.

## **5. Enclosing Scope**

An **enclosing scope** exists when a function is defined inside another function.

The inner function can access variables created in its outer function.

### **5.1 Basic Enclosing Scope**

```python
def outer():
    name = "Mahfuz"

    def inner():
        print(name)

    inner()

outer()
```

**Output:**

```plaintext
Mahfuz
```

**Working principle:**

1. `outer()` is the outer function.
2. `name` is created inside `outer()`.
3. `inner()` is defined inside `outer()`.
4. `inner()` can access the variable `name` from its enclosing scope.

### **5.2 Multiple Nested Functions**

```python
def outer():
    name = "Mahfuz"

    def middle():
        def inner():
            print(name)

        inner()

    middle()

outer()
```

**Output:**

```plaintext
Mahfuz
```

**Working principle:**

The innermost function can access a variable from an enclosing function, even when another function exists between them.

### **5.3 Changing an Enclosing Variable Using&#x20;**`nonlocal`

Use `nonlocal` when you want to reassign a variable from the nearest enclosing function scope.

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

1. `score` is created inside `outer()`.
2. `inner()` accesses the enclosing variable.
3. `nonlocal score` tells Python to use the enclosing variable.
4. `score += 5` changes its value.
5. The outer function prints the updated value.

### **5.4 Without&#x20;**`nonlocal`

```python
def outer():
    score = 10

    def inner():
        score = 50
        print("Inner:", score)

    inner()

    print("Outer:", score)

outer()
```

**Output:**

```plaintext
Inner: 50
Outer: 10
```

**Working principle:**

Without `nonlocal`, the assignment creates a new local variable inside `inner()`. The enclosing variable remains unchanged.

## **6. Built-in Scope**

**Built-in scope** contains names that Python provides automatically.

These names are available throughout Python programs without needing to define them yourself.

Examples include:

- `print()`
- `len()`
- `type()`
- `int()`
- `str()`
- `float()`
- `sum()`
- `max()`
- `min()`
- `range()`

### **6.1 Using Built-in Functions**

```python
numbers = [10, 20, 30, 40]

print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))
```

**Output:**

```plaintext
4
100
40
10
```

**Working principle:**

Python searches for these function names in its built-in namespace when they are not found in local, enclosing, or global scope.

### **6.2 Avoid Overwriting Built-in Names**

Do not use built-in function names as variable names.

**Incorrect:**

```python
# sum = 100
# print(sum([10, 20, 30]))
```

Here, assigning to `sum` replaces access to the built-in `sum()` name in the current scope.

**Correct:**

```python
total = 100

numbers = [10, 20, 30]

print(sum(numbers))
print(total)
```

**Output:**

```plaintext
60
100
```

## **7. The LEGB Rule**

Python uses the **LEGB rule** to determine where to search for a variable.

LEGB stands for:

| Letter | Scope     | Meaning                   |
| ------ | --------- | ------------------------- |
| L      | Local     | Current function          |
| E      | Enclosing | Outer function            |
| G      | Global    | Module level              |
| B      | Built-in  | Python built-in namespace |

**Searching order:**

**L — Local Scope**

Current function

**E — Enclosing Scope**

Outer function

**G — Global Scope**

Module level

**B — Built-in Scope**

Python built-in names

### **7.1 Understanding LEGB With an Example**

```python
name = "Global"

def outer():
    name = "Enclosing"

    def inner():
        name = "Local"
        print(name)

    inner()

outer()
```

**Output:**

```plaintext
Local
```

**Working principle:**

Python searches for `name` in this order:

1. Local scope: Finds `"Local"`.
2. Stops searching because the variable is found.

### **7.2 Understanding LEGB With All Four Scopes**

```python
name = "Global"

def outer():
    name = "Enclosing"

    def inner():
        name = "Local"
        print(name)

    inner()

outer()

print(name)
print(len("Python"))
```

**Output:**

```plaintext
Local
Global
6
```

**Working principle:**

- `inner()` finds `name` in local scope.
- The final `print(name)` finds the global variable.
- `len()` is found in built-in scope.

**Important:** Python uses LEGB primarily for name lookup inside functions. Class scopes have some additional lookup rules.

## **8. The&#x20;**`global`**&#x20;Keyword**

The `global` keyword allows a function to refer to and reassign a variable in the module's global scope.

### **8.1 Basic Example**

```python
count = 0

def increase():
    global count
    count += 1

increase()
increase()
increase()

print(count)
```

**Output:**

```plaintext
3
```

**Working principle:**

Each function call updates the same global variable instead of creating a separate local variable.

### **8.2 Global Variable in Multiple Functions**

```python
balance = 1000

def deposit(amount):
    global balance
    balance += amount

def withdraw(amount):
    global balance
    balance -= amount

deposit(500)
withdraw(200)

print(balance)
```

**Output:**

```plaintext
1300
```

**Working principle:**

Both functions update the same global variable.

### **8.3 Global Declaration Must Come Before Use**

A `global` declaration must appear before the variable is used in that function.

```python
number = 10

def change():
    global number
    number = 20

change()

print(number)
```

**Output:**

```plaintext
20
```

## **9. The&#x20;**`nonlocal`**&#x20;Keyword**

The `nonlocal` keyword allows an inner function to reassign a variable from its nearest enclosing function scope.

### **9.1 Basic Example**

```python
def outer():
    number = 10

    def inner():
        nonlocal number
        number = 20

    inner()

    print(number)

outer()
```

**Output:**

```plaintext
20
```

### **9.2 Counter Using&#x20;**`nonlocal`

```python
def counter():
    count = 0

    def increase():
        nonlocal count
        count += 1
        return count

    return increase

my_counter = counter()

print(my_counter())
print(my_counter())
print(my_counter())
```

**Output:**

```plaintext
1
2
3
```

**Working principle:**

1. `counter()` creates the variable `count`.
2. It defines the inner function `increase()`.
3. `return increase` returns the function itself.
4. `my_counter` stores that function.
5. Each call increases the enclosing `count`.
6. The value remains available between calls because the returned function retains access to its enclosing environment.

This behavior is called a **closure**.

## **10. Difference Between&#x20;**`global`**&#x20;and&#x20;**`nonlocal`

Both keywords allow reassignment of variables outside the current function, but they refer to different scopes.

| `global`                           | `nonlocal`                             |
| ---------------------------------- | -------------------------------------- |
| Refers to module-level variables   | Refers to enclosing function variables |
| Used with global scope             | Used with enclosing scope              |
| Does not require an outer function | Requires an enclosing function binding |
| Can be used in nested functions    | Can be used in nested functions        |
| Reassigns a global name            | Reassigns an enclosing name            |

**Example of&#x20;**`global`**:**

```python
number = 10

def change():
    global number
    number = 20

change()

print(number)
```

**Output:**

```plaintext
20
```

**Example of&#x20;**`nonlocal`**:**

```python
def outer():
    number = 10

    def inner():
        nonlocal number
        number = 20

    inner()

    print(number)

outer()
```

**Output:**

```plaintext
20
```

## **11. Variable Shadowing**

Variable shadowing happens when a variable in an inner scope has the same name as a variable in an outer scope.

### **11.1 Basic Shadowing**

```python
name = "Mahfuz"

def show():
    name = "Rahim"
    print(name)

show()

print(name)
```

**Output:**

```plaintext
Rahim
Mahfuz
```

**Working principle:**

The local variable `name` shadows the global variable inside the function.

### **11.2 Shadowing in Nested Functions**

```python
def outer():
    name = "Mahfuz"

    def inner():
        name = "Rahim"
        print(name)

    inner()
    print(name)

outer()
```

**Output:**

```plaintext
Rahim
Mahfuz
```

**Working principle:**

The inner function creates its own local variable, so it does not modify the enclosing variable.

## **12. Scope and Variable Lifetime**

Scope determines where a variable can be accessed. Lifetime refers to how long an object or variable binding remains available.

### **12.1 Local Variable Lifetime**

```python
def show():
    number = 100
    print(number)

show()
```

**Output:**

```plaintext
100
```

The local variable name is available during the function execution.

### **12.2 Global Variable Lifetime**

```python
number = 100

def show():
    print(number)

show()
show()
print(number)
```

**Output:**

```plaintext
100
100
100
```

The global variable remains available while its module namespace exists.

### **12.3 Persistent Local State Using Closures**

Normally, a local variable is recreated on each function call. A closure can preserve access to an enclosing variable.

```python
def create_counter():
    count = 0

    def increase():
        nonlocal count
        count += 1
        print(count)

    return increase

counter = create_counter()

counter()
counter()
counter()
```

**Output:**

```plaintext
1
2
3
```

**Working principle:**

The inner function retains access to `count` even after `create_counter()` has finished executing.

## **13. Scope in Loops and Conditional Statements**

Python has an important difference from some other programming languages: `if`, `for`, and `while` blocks do not create a separate local scope.

### **13.1 Variable Inside an&#x20;**`if`**&#x20;Statement**

```python
if True:
    name = "Mahfuz"

print(name)
```

**Output:**

```plaintext
Mahfuz
```

**Working principle:**

The `if` block does not create a new scope. The variable remains accessible in the surrounding scope.

### **13.2 Variable Inside a&#x20;**`for`**&#x20;Loop**

```python
for number in range(1, 4):
    print(number)

print("Last number:", number)
```

**Output:**

```plaintext
1
2
3
Last number: 3
```

**Working principle:**

The loop variable `number` remains accessible in the surrounding scope after the loop finishes, provided the loop ran at least once.

### **13.3 Variable Inside a Function and Loop**

```python
def show_numbers():
    for number in range(1, 4):
        print(number)

    print("Last number:", number)

show_numbers()

# print(number)
```

**Output:**

```plaintext
1
2
3
Last number: 3
```

**Working principle:**

The loop does not create its own scope, but the entire function does. Therefore, `number` is local to `show_numbers()`.

## **14. Scope in Modules**

A Python module is a `.py` file containing Python code, variables, and functions.

Each module has its own global namespace.

### **14.1 Creating a Module**

Create a file named `student.py`:

```python
student_name = "Mahfuz"
student_age = 22

def show_student():
    print(student_name)
    print(student_age)
```

Create another file named `main.py`:

```python
import student

print(student.student_name)
print(student.student_age)

student.show_student()
```

**Output:**

```plaintext
Mahfuz
22
Mahfuz
22
```

**Working principle:**

1. `import student` imports the module.
2. `student.student_name` accesses a variable in that module.
3. `student.show_student()` calls its function.
4. The module's variables and functions are accessed through its namespace.

### **14.2 Importing Specific Names**

You can import individual variables and functions.

```python
from student import student_name, show_student

print(student_name)

show_student()
```

**Working principle:**

The selected names become directly accessible in the importing module's namespace.

## **15. Namespace and Scope**

A **namespace** is a collection that maps names to objects.

A **scope** is the region where those names can be accessed.

In simple words:

- Namespace = where names are stored and associated with objects.
- Scope = where those names can be used.

### **15.1 Using&#x20;**`globals()`

The `globals()` function returns a dictionary representing the current module's global namespace.

```python
name = "Mahfuz"
age = 22

print(globals()["name"])
print(globals()["age"])
```

**Output:**

```plaintext
Mahfuz
22
```

### **15.2 Using&#x20;**`locals()`

The `locals()` function returns a mapping representing the current local namespace.

```python
def show():
    name = "Mahfuz"
    age = 22

    print(locals())

show()
```

**Output:**

```plaintext
{'name': 'Mahfuz', 'age': 22}
```

**Working principle:**

- `globals()` provides access to the module's global namespace.
- `locals()` provides information about the current local namespace.
- Avoid relying on modifying the dictionary returned by `locals()` to change local variables inside functions.

## **16. Common Scope Errors**

### **16.1 NameError**

Occurs when Python cannot find a variable name in the accessible scopes.

```python
def greet():
    name = "Mahfuz"

# print(name)
```

**Error:**

```plaintext
NameError: name 'name' is not defined
```

**Reason:** `name` is local to the function.

### **16.2 UnboundLocalError**

Occurs when Python treats a variable as local because of an assignment inside a function, but the function tries to read it before assigning a local value.

```python
number = 10

def show():
    # print(number)
    number = 20

show()
```

**Error:**

```plaintext
UnboundLocalError
```

**Reason:**

Python determines that `number` is local to `show()` because it is assigned inside the function. The attempted read happens before the local assignment.

**Correct using&#x20;**`global`**:**

```python
number = 10

def show():
    global number
    print(number)
    number = 20

show()

print(number)
```

**Output:**

```plaintext
10
20
```

### **16.3 Using&#x20;**`nonlocal`**&#x20;Without an Enclosing Variable**

```python
def outer():
    def inner():
        # nonlocal number
        pass

    inner()

outer()
```

If `nonlocal number` is uncommented, Python raises a `SyntaxError` because no enclosing function scope contains a binding for `number`.

## **17. Complete Practical Example: Player Scope**

This example combines local, global, enclosing, and nonlocal scope.

```python
# Global variable
player_name = "Mahfuz"
player_level = 10


def player_game():

    # Enclosing variable
    health = 100

    def take_damage(damage):

        # Local variable
        remaining_damage = damage

        # Access enclosing variable
        nonlocal health

        health -= remaining_damage

        print(f"Player: {player_name}")
        print(f"Level: {player_level}")
        print(f"Damage: {remaining_damage}")
        print(f"Remaining Health: {health}")

    take_damage(20)
    take_damage(30)

    print(f"Final Health: {health}")


player_game()
```

**Output:**

```plaintext
Player: Mahfuz
Level: 10
Damage: 20
Remaining Health: 80
Player: Mahfuz
Level: 10
Damage: 30
Remaining Health: 50
Final Health: 50
```

**Working principle:**

1. `player_name` and `player_level` belong to global scope.
2. `health` belongs to the enclosing scope of `take_damage()`.
3. `remaining_damage` belongs to the local scope of `take_damage()`.
4. `nonlocal health` allows the inner function to update the enclosing variable.
5. The global variables can be read without using `global`.
6. The final health is printed from the outer function.

## **18. Important Things to Remember**

| Concept             | Meaning                                                 |
| ------------------- | ------------------------------------------------------- |
| Scope               | Where a variable can be accessed                        |
| Local               | Variable inside a function                              |
| Enclosing           | Variable inside an outer function                       |
| Global              | Variable at module level                                |
| Built-in            | Python-provided names                                   |
| LEGB                | Local, Enclosing, Global, Built-in                      |
| `global`            | Reassign a global variable                              |
| `nonlocal`          | Reassign an enclosing variable                          |
| Shadowing           | Inner variable uses the same name as outer variable     |
| Lifetime            | How long a variable binding or object remains available |
| Namespace           | Collection of names and their objects                   |
| `globals()`         | Access global namespace information                     |
| `locals()`          | Access local namespace information                      |
| Closure             | Inner function retaining access to enclosing variables  |
| `NameError`         | Name cannot be found                                    |
| `UnboundLocalError` | Local variable accessed before assignment               |

## **19. Practice Tasks**

Try these exercises yourself without copying the complete examples.

### **Beginner Level**

- Create a local variable inside a function.
- Try accessing a local variable outside its function.
- Create a global variable and access it inside a function.
- Create two functions with local variables having the same name.
- Create a function with a parameter and print its value.
- Create a global variable and print it from three different functions.

### **Intermediate Level**

- Create a function that changes a global variable using `global`.
- Create a nested function that accesses an enclosing variable.
- Change an enclosing variable using `nonlocal`.
- Create an example of variable shadowing.
- Create a counter using `nonlocal`.
- Use `globals()` to access a global variable.
- Use `locals()` to inspect local variables.
- Create a loop inside a function and check the loop variable's scope.

### **Advanced Beginner Level**

- Create a program demonstrating all four LEGB scopes.
- Create a player health system using global and enclosing variables.
- Create a bank account program using global scope.
- Create a closure that remembers a user's score.
- Create two Python modules and access variables from one module in another.
- Demonstrate the difference between `global` and `nonlocal`.
- Create a nested function that maintains a counter without using a global variable.

## **20. Final Summary**

Python scope determines where variables and names can be accessed.

The most important concept is the **LEGB rule**:

1. **Local:** Search inside the current function.
2. **Enclosing:** Search inside outer functions.
3. **Global:** Search at the module level.
4. **Built-in:** Search in Python's built-in namespace.

Remember these three important rules:

- Use `global` when you need to reassign a module-level variable inside a function.
- Use `nonlocal` when you need to reassign a variable from an enclosing function.
- Use local variables whenever possible to keep functions independent and easier to manage.

**Main takeaway:** Understanding scope helps you control where variables are created, accessed, and modified. It is essential for writing organized Python programs, especially when working with functions, nested functions, and larger projects.
