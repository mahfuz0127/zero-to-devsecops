# Variable declaration
x = 5
y = 6

variable = 12.90
a = True
b = "100"
enemy = None

# Type cheaking
print(f"{x} is a/an", type(x).__name__)
print(f"{variable} is a/an", type(variable).__name__)
print(f"{a} is a/an", type(a).__name__)
print(f"{b} is a/an", type(b).__name__)

print(enemy is None)
print(f"{enemy} is a/an", type(enemy).__name__)

# math string
sentence_start = "You have "
sentence_end = " health"

player1_health = "1200"
player2_health = "1100"

print(sentence_start, player1_health, sentence_end)
print(sentence_start, player2_health, sentence_end)

player_name = "Charles"
greeting = "Well met,"
quest_start = "The local mine has been taken over by orcs!"
quest_end = "We need your help taking it back."
space = " "

complete_greeting = greeting + space + player_name
print(complete_greeting)
print(quest_start)
print(quest_end)

# spellbook
game_one_score = 97
game_two_score = 92
game_three_score = 106
game_four_score = 105

average_score = (
    game_one_score + game_two_score + game_three_score + game_four_score
) / 4
print(round(average_score))

# charecter report
name = "Lopen"
level = 25
character_class = "Windrunner"
magic_resistance = 10.5
account_active = True

print("Character Report")
print(f"{name} is a level {level} {character_class}.")
print(f"They have {magic_resistance} magic resistance.")
print(f"Their account is currently active: {account_active}")

print("=========================")
print("Character Report Complete")
print("Data types:")
print(
    f"name: {type(name).__name__}, level: {type(level).__name__}, character_class: {type(character_class).__name__}"
)
print(f"magic_resistance: {type(magic_resistance).__name__}")
print(f"account_active: {type(account_active).__name__}")
