## Lesson 2: Variables and Data Types

A **variable** is a name that refers to a value, so you can use it again later.

```python
name = "Rahim"
age = 20

print(name)
print("Age:", age)
```

`=` means "store the value on the right under the name on the left".

### Naming rules
```python
my_name = "Karim"    # good
age2 = 25            # good
2age = 25            # error: can't start with a number
my name = "A"        # error: no spaces
class = "Ten"        # error: reserved word
```
Names are case-sensitive, so `age` and `Age` are different variables.

### The four basic data types

| Type | Meaning | Example |
|---|---|---|
| `str` | text | `"Dhaka"` |
| `int` | whole number | `42` |
| `float` | decimal number | `3.14` |
| `bool` | true or false | `True`, `False` |

```python
city = "Dhaka"
students = 30
price = 99.5
is_open = True

print(type(city))     # <class 'str'>
print(type(price))    # <class 'float'>
```

### Changing values
```python
score = 10
score = score + 5    # 15
score += 5           # 20 (shortcut)
```

### Converting types
```python
a = "5"
b = "3"
print(a + b)              # 53 (text is joined)
print(int(a) + int(b))    # 8  (numbers are added)

age = 20
print("I am " + str(age))    # text + number needs str()
print(f"I am {age}")         # f-string, the easier way
```

## Practice
1. Create variables for your name, age, height and whether you are a student. Print each one.
2. Print the type of each variable.
3. Set `x = "100"`, convert it to a number and add 50.
4. Use an f-string to print: `My name is ___ and I am ___ years old.`

## Challenges
**Easy:** Store the length and width of a rectangle, then print its area.

**Medium:** Swap the values of `a = 5` and `b = 10`, so that `a` is 10 and `b` is 5.

**Hard:** Predict the output **before** running this, then explain it:
```python
x = 5
y = x
x = 8
print(y)
print("3" * 3)
print(int(7.9))
print(bool(""), bool("False"))
```

---
