sec = int(input("Enter the number of secondes: "))

min = sec // 60
sec %= 60

hour = min // 60
min %= 60

print(f"{hour} hour, {min} minutes, {sec} seconds")
