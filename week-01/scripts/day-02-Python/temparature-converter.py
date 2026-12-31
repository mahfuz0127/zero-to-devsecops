import math

temp = float(input("Enter the Temperature: "))
forms = input("Ente the unit(C/F/K): ").upper()

if forms == "F":
    print(f"{temp} Fahrenheit = {(temp-32)*(5/9)} Celsius.")
    print(f"{temp} Fahrenheit = {(temp-32)*(5/9)+273.15} Kelvin.")
elif forms == "C":
    print(f"{temp} Celsius = {(temp*(9/5))+32} Fahrenheit.")
    print(f"{temp} Celsius = {temp+273.15} Kelvin.")
else:
    print(f"{temp} Kelvin = {temp-273.15} Celsius.")
    print(f"{temp} Kelvin = {(temp-273.15)*(9/5)+32} Fahrenheit.")
