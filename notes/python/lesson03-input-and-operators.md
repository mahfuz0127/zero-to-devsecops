## Lesson 3: Input and Operators

### Getting input from the user
```python
name = input("What is your name? ")
print(f"Hello, {name}!")
```

`input()` **always returns a string**, so convert it when you need a number.

```python
age = int(input("Your age: "))
height = float(input("Height in feet: "))
print(f"Next year you will be {age + 1}")
```

### Arithmetic operators
```python
a = 17
b = 5

print(a + b)    # 22   add
print(a - b)    # 12   subtract
print(a * b)    # 85   multiply
print(a / b)    # 3.4  divide
print(a // b)   # 3    divide and round down
print(a % b)    # 2    remainder
print(2 ** 3)   # 8    power
```

### Comparison operators
These give `True` or `False`.
```python
print(10 > 5)     # True
print(10 == 5)    # False  (equal to)
print(10 != 5)    # True   (not equal to)
print(10 <= 10)   # True
```
Remember: `=` stores a value, while `==` compares two values.

### Logical operators
```python
age = 20
has_id = False

print(age >= 18 and has_id)    # False (both must be true)
print(age >= 18 or has_id)     # True  (at least one is true)
print(not has_id)              # True  (reverses it)
```

### Example: shopping bill
```python
price = float(input("Price per item: "))
quantity = int(input("Quantity: "))
total = price * quantity
print(f"Total: {total:.2f} taka")   # .2f shows 2 decimals
```

## Practice
1. Ask for two numbers and print their sum, difference and product.
2. Ask for the user's birth year and print their approximate age.
3. Ask for a number and print the remainder when it's divided by 2.
4. Ask for the radius of a circle and print its area (use `3.1416`).

## Challenges
**Easy:** Convert Celsius to Fahrenheit: `F = C * 9/5 + 32`.

**Medium:** Ask for a bill amount and the number of friends. Add a 10% tip and show what each person pays.

**Hard:** Ask for a number of seconds and show hours, minutes and seconds. For example, `3725` gives `1 hour, 2 minutes, 5 seconds`. *Hint: use `//` and `%`.*
