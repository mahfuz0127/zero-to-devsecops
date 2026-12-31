
## Lesson 1: Setup and first program

**What is Python?** It's a programming language that reads almost like English. People use it for websites, automation, data analysis and AI.

**Setup**
1. Download Python from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add Python to PATH"** during installation.
2. Open **IDLE** (installed with Python on Windows and Mac) or **VS Code**.
3. Create a file named `hello.py`, write your code, and run it (F5 in IDLE).

On a phone, you can use an app such as Pydroid 3 (Android) or an online Python editor.

### Your first program
```python
print("Hello, World!")
```
Output:
```
Hello, World!
```
`print()` shows something on the screen. Text goes inside quotes and is called a **string**.

### More examples
```python
# This is a comment. Python ignores it.

print("I am learning Python")
print('Single quotes work too')

print(25)         # a number needs no quotes
print(10 + 5)     # 15  (Python calculates it)
print("10 + 5")   # 10 + 5  (quotes make it plain text)

print("Age:", 20)                # Age: 20
print("A", "B", "C", sep="-")    # A-B-C
print("Hello", end=" ")          # stay on the same line
print("friend")                  # Hello friend

print("Line one\nLine two")      # \n starts a new line
```

### Common mistakes
```python
Print("Hi")     # wrong: capital P
print(Hi)       # wrong: missing quotes
print("Hi"      # wrong: missing )
```

## Practice
1. Print your name.
2. Print your name, country and hobby on three separate lines.
3. Print the result of `45 * 12`.
4. Print `2026-12-30` using `sep`.

## Challenges
**Easy:** Print this shape.
```
*
**
***
****
```
**Medium:** Make a "profile card" with a border, showing your name, age and goal.

**Hard:** Print all three lines below using only **one** `print()`.
```
Python
is
fun
```

---
