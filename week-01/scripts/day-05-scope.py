# scope
def get_max_health(modifier, level):
    return modifier * level


my_modifier = 5
my_level = 10

max_health = get_max_health(my_modifier, my_level)
print(f"max health is : {max_health}")

print("=" * 50)  # =========================================

player_level = 5


def calculate_health(modifier):
    return player_level * modifier


def calculate_primary_state(armor_bonus, modifier):
    return armor_bonus + modifier + player_level


print(f"Charecter has {calculate_health(10)} max health.")
print(f"Charecter has {calculate_primary_state(3, 8)} primary state.")

print("=" * 50)  # =========================================
print("=" * 50)  # =========================================
