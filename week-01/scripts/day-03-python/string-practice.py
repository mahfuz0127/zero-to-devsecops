name = input("Enter you name: ")

print(f"Wellcome Mr/Mrs {name.capitalize()}{len(name)}")
print(f"{name[0]}{"_" * (len(name)-2)}{name[-1]}")

about = input("describe yourself in one line: ")

print(f"There is {about.count("a")} number of a is appaer.")
print(about.replace(" ", "_"))

