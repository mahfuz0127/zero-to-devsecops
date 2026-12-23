# fuction basic area of circle
def area_of_circle(radius):
    pi = 3.1416
    area = pi * radius * radius
    return area


length = 23
circle_area = area_of_circle(length)
print(f"The area of circle: {circle_area}")

print("_" * 50)  # Divider


def get_title(first_name, last_name, job):
    title = first_name + " " + last_name + " the " + job
    return title


def test1(first_name, last_name, job):
    title = get_title(first_name, last_name, job)
    print("First name:", first_name)
    print("Last name:", last_name)
    print("Job:", job)
    print("Title:", title)
    print("=====================================")


test1("Frodo", "Baggins", "warrior")
test1("Bilbo", "Baggins", "thief")
test1("Gandalf", "The Grey", "wizard")
test1("Aragorn", "Son of Arathorn", "ranger")


print("_" * 50)  # Divider


def main():
    print("Fantasy Quest is booting up...")
    print("Game is running!")


main()

print("_" * 50)  # Divider


def to_celsius(f):  # parameter
    return 5 / 9 * (f - 32)


def test2(f):
    c = round(to_celsius(f), 2)
    print(f, "degrees fahrenheit is", c, "degrees celsius")


test2(100)  # argument
test2(88)
test2(104)
test2(112)

print("_" * 50)  # Divider


def get_punched(health, armor=0):
    damage = 50 - armor
    new_health = health - damage
    return new_health


def get_slashed(health, armor=0):
    damage = 100 - armor
    new_health = health - damage
    return new_health


def test(health, armor):
    print(f"Running tests for health {health} and armor {armor}")
    print("========================================")
    print(f"Health: {health}, Armor: {armor}")
    print(f"Health after punch: {get_punched(health, armor)}")
    print("----------------------------------------")
    print(f"Health: {health}, Armor: {armor}")
    print(f"Health after slash: {get_slashed(health, armor)}")
    print("----------------------------------------")
    print(f"Health: {health}, Armor: no armor!")
    print(f"Health after slash: {get_slashed(health)}")
    print("----------------------------------------")
    print(f"Health: {health}, Armor: no armor!")
    print(f"Health after punch: {get_punched(health)}")
    print("----------------------------------------\n")


test(400, 5)
test(300, 3)
test(200, 1)
