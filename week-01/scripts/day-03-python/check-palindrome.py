text = input("Enter a word to check is it pallindrome: ").lower()

print(f"Is {text} pallindrome = return {text == text[::-1]}")