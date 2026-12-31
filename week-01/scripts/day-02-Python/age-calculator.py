from datetime import date

print("...Enter your birth date...")
year = int(input("year: "))
month = int(input("Month: "))
day = int(input("Day: "))

birth_date = date(year, month, day)

today = date.today()

age = today.year - birth_date.year

if (today.month, today.day) < (birth_date.month, birth_date.day):
    age -= 1

print(f"Your age is {age} Years")


"""===========================================
Code	Purpose
date.today()	Gets today's date
date()	Creates a date object
date.fromisoformat()	Converts date string into a date
.year	Extracts the year
.month	Extracts the month
.day	Extracts the day
int()	Converts input into an integer
"""
