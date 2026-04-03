import random
import string

# take input
length = int(input("Enter password length: "))

if length < 4:
    print("Password length should be at least 4")
else:
    include_digits = input("Include numbers? (y/n): ")
    include_symbols = input("Include symbols? (y/n): ")

    characters = string.ascii_letters

    if include_digits == 'y':
        characters += string.digits

    if include_symbols == 'y':
        characters += string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("Generated Password:", password)