# **Python Introduction (**`introduction.md`**)**

## **1. Introduction to Python**

Python is a **high-level, interpreted, general-purpose programming language**. It is designed to be easy to read, write, and understand.

Python uses simple English-like syntax, making it beginner-friendly.

**Example:**

```python
print("Hello, World!")
```

**Output:**

```plaintext
Hello, World!
```

**Working principle:**

1. We write Python instructions in a `.py` file.
2. The Python interpreter reads the instructions.
3. Python executes the instructions.
4. The result appears on the screen.

## **2. What is Python?**

- Created by **Guido van Rossum**.
- First released in 1991.
- High-level programming language.
- Interpreted language.
- Dynamically typed language.
- Object-oriented and supports multiple programming paradigms.
- Open-source and free to use.
- Uses indentation to organize code blocks.

### **What can we do with Python?**

| Area                    | Usage                               |
| ----------------------- | ----------------------------------- |
| Web Development         | Build websites and web applications |
| Automation              | Automate repetitive tasks           |
| AI and Machine Learning | Build intelligent systems           |
| Data Science            | Analyze and visualize data          |
| Cybersecurity           | Security testing and scripting      |
| Networking              | Network automation and monitoring   |
| Game Development        | Create simple games                 |
| Software Development    | Build desktop applications          |

## **3. How Python Works**

Python code generally follows this execution process:

**Python Source Code**

example.py

**Python Interpreter**

Compiles source code into bytecode and executes it using the Python Virtual Machine (PVM).

**Output**

Displays the result or performs an operation.

**Working principle:**

1. Write Python code in a `.py` file.
2. Python compiles the source code into bytecode.
3. The Python Virtual Machine (PVM) executes the bytecode.
4. The program produces the expected output.

## **4. The&#x20;**`print()`**&#x20;Function**

The `print()` function is a built-in Python function used to display information on the screen.

It can display:

- Text (strings).
- Numbers.
- Variables.
- Mathematical calculations.
- Multiple values.
- Results of expressions.

### **4.1 Print Text (String)**

```python
print("Hello World")
print('Hello Python')
```

**Output:**

```plaintext
Hello World
Hello Python
```

**Working principle:**

- `print()` tells Python to display something.
- Text must be written inside quotation marks.
- Both single (`' '`) and double (`" "`) quotation marks work.
- Each `print()` normally displays its output on a new line.

### **4.2 Print Numbers**

```python
print(10)
print(100)
print(3.14)
print(-50)
```

**Output:**

```plaintext
10
100
3.14
-50
```

**Working principle:**

Numbers do not need quotation marks. Python recognizes them as numeric values instead of strings.

### **4.3 Print Multiple Values**

```python
print("Name:", "Mahfuz")
print("Age:", 22)
print("Python", "Linux", "Git")
```

**Output:**

```plaintext
Name: Mahfuz
Age: 22
Python Linux Git
```

**Working principle:**

The comma separates multiple values. By default, `print()` inserts a space between them.

### **4.4 Print Variables**

```python
name = "Mahfuz"
age = 22
country = "Bangladesh"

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

- A variable stores a value in memory.
- `print()` reads the value stored in the variable.
- The variable name is written without quotation marks.

### **4.5 Print Mathematical Operations**

```python
print(10 + 5)
print(10 - 5)
print(10 * 5)
print(10 / 5)
print(10 // 3)
print(10 % 3)
print(2 ** 3)
```

**Output:**

```plaintext
15
5
50
2.0
3
1
8
```

**Working principle:**

Python calculates the mathematical expression first, then `print()` displays the result.

| Operator | Meaning             | Example   |
| -------- | ------------------- | --------- |
| `+`      | Addition            | `10 + 5`  |
| `-`      | Subtraction         | `10 - 5`  |
| `*`      | Multiplication      | `10 * 5`  |
| `/`      | Division            | `10 / 5`  |
| `//`     | Floor division      | `10 // 3` |
| `%`      | Modulus (remainder) | `10 % 3`  |
| `**`     | Exponentiation      | `2 ** 3`  |

### **4.6 Print Using&#x20;**`sep`

The `sep` parameter defines what appears between multiple values.

```python
print("Python", "Java", "C++", sep=" | ")
print("2026", "12", "28", sep="-")
print("A", "B", "C", sep="")
```

**Output:**

```plaintext
Python | Java | C++
2026-12-28
ABC
```

**Working principle:**

- `sep` means separator.
- Its default value is a single space (`" "`).
- You can change it to a symbol, character, or empty string.

### **4.7 Print Using&#x20;**`end`

The `end` parameter defines what happens at the end of a print statement.

```python
print("Hello", end=" ")
print("World")
```

**Output:**

```plaintext
Hello World
```

Another example:

```python
print("Python", end=" -> ")
print("Programming", end=" -> ")
print("Automation")
```

**Output:**

```plaintext
Python -> Programming -> Automation
```

**Working principle:**

- By default, `print()` ends with a newline (`\n`).
- `end=" "` replaces the newline with a space.
- `end=""` removes the ending character.
- This allows multiple print statements to display on the same line.

### **4.8 Print Using Escape Characters**

Escape characters control special formatting inside strings.

```python
print("Hello\nWorld")
print("Python\tProgramming")
print("He said, \"Hello\"")
print("It's Python")
print("C:\\Users\\Mahfuz")
```

**Output:**

```plaintext
Hello
World
Python  Programming
He said, "Hello"
It's Python
C:\Users\Mahfuz
```

**Working principle:**

Escape characters start with a backslash (`\`) and represent special characters.

| Escape | Meaning               |
| ------ | --------------------- |
| `\n`   | New line              |
| `\t`   | Horizontal tab        |
| `\"`   | Double quotation mark |
| `\'`   | Single quotation mark |
| `\\`   | Backslash             |

### **4.9 Print Using f-Strings**

An f-string allows variables and expressions to be inserted directly inside a string.

```python
name = "Mahfuz"
age = 22

print(f"My name is {name}")
print(f"I am {age} years old")
print(f"Next year I will be {age + 1}")
```

**Output:**

```plaintext
My name is Mahfuz
I am 22 years old
Next year I will be 23
```

**Working principle:**

1. Put `f` before the quotation mark.
2. Write variables or expressions inside `{}`.
3. Python evaluates the expressions.
4. The values are inserted into the string.

### **4.10 Print Using&#x20;**`.format()`

The `.format()` method inserts values into placeholders `{}`.

```python
name = "Mahfuz"
age = 22

print("My name is {} and I am {} years old".format(name, age))
```

**Output:**

```plaintext
My name is Mahfuz and I am 22 years old
```

**Working principle:**

- `{}` represents a placeholder.
- `.format()` supplies the values.
- Values are inserted into placeholders in order.

### **4.11 Print Using String Concatenation**

Concatenation means joining strings together using `+`.

```python
first_name = "Mahfuz"
last_name = "Ahmed"

print(first_name + " " + last_name)
```

**Output:**

```plaintext
Mahfuz Ahmed
```

**Working principle:**

The `+` operator joins strings together. A space must be added manually if you want a space between words.

### **4.12 Print Multiple Lines**

You can use triple quotation marks to print multiple lines.

```python
print("""
Name: Mahfuz
Language: Python
OS: CachyOS
Goal: Automation
""")
```

**Output:**

```plaintext
Name: Mahfuz
Language: Python
OS: CachyOS
Goal: Automation
```

**Working principle:**

Triple quotation marks (`""" """`) allow a string to contain multiple lines without writing `\n` manually.

### **4.13 Print Boolean Values**

```python
print(True)
print(False)

is_learning = True
print(is_learning)
```

**Output:**

```plaintext
True
False
True
```

**Working principle:**

Boolean values represent logical states: `True` and `False`. They are not written inside quotation marks.

### **4.14 Print Data Types**

Python provides the `type()` function to identify a value's data type.

```python
print(type("Hello"))
print(type(100))
print(type(3.14))
print(type(True))
```

**Output:**

```plaintext
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

**Working principle:**

- `type()` checks the data type of a value.
- `print()` displays the returned information.

## **5. Complete Print Example**

This example combines different printing techniques into one program.

```python
name = "Mahfuz"
age = 22
language = "Python"
hours = 5

print("===== Student Information =====")

print("Name:", name)
print("Age:", age)
print("Language:", language)

print("-" * 30)

print(f"My name is {name}.")
print(f"I am {age} years old.")
print(f"I study {language} for {hours} hours.")

print("-" * 30)

print("Learning", "Python", "Programming", sep=" -> ")

print("My learning journey:", end=" ")
print("Started!")

print(f"Next year my age will be {age + 1}.")
```

**Working principle:**

1. Variables store student information.
2. `print()` displays text and variable values.
3. `"=" * 30` repeats a character 30 times.
4. f-strings combine text and variable values.
5. `sep` separates multiple values.
6. `end` controls the ending of a print statement.
7. Python evaluates calculations before displaying them.

## **6. Important Things to Remember**

| Concept     | Remember                              |
| ----------- | ------------------------------------- |
| `print()`   | Displays information                  |
| `"Hello"`   | String (text)                         |
| `100`       | Integer                               |
| `3.14`      | Float                                 |
| `True`      | Boolean                               |
| `type()`    | Checks data type                      |
| `sep`       | Separates printed values              |
| `end`       | Controls the ending                   |
| `\n`        | New line                              |
| `\t`        | Tab space                             |
| `f"{}"`     | Inserts variables and expressions     |
| `.format()` | Inserts values into placeholders      |
| `+`         | Joins strings                         |
| `*`         | Repeats strings or multiplies numbers |

## **7. Practice Tasks**

Try these yourself without copying the examples.

- Print your name, age, and country.
- Print your name and age on the same line.
- Print three programming languages using `sep`.
- Print a sentence using an f-string.
- Print the result of five mathematical operations.
- Print a table using `\n` and `\t`.
- Print a line of 50 `=` characters.
- Display the data types of five different values.

**Main takeaway:** Python's `print()` function is the basic way to display information. Understanding its parameters (`sep`, `end`) and combining it with variables, expressions, and strings will help you build more useful programs.