word = "Python"

print(word[0]) 
print(word[-1])
print(word[0:3])
print(word[3:])
print(word[:4])
print(word[::-1])
print(f"{word} string length: {len(word)}")

text = "   I love Python.   "

print(text.strip())
print(text.upper())
print(text.strip().title())
print(text.replace("love", "enjoy"))
print(text.count(" "))
print(text.find("Python"))
print("Python" in text)
print(text.split())
print("-".join(["a","b","c"]))

name = "rahim"
#name[0] = "R"  # error
name = name.capitalize()  # correct: make a new string
print(name)  # Rahim
