import random
import string


# User input
length = int(input("Enter required password length: "))


# Characters to use
characters = string.ascii_letters + string.digits + string.punctuation


# Generate password
password = ""
for i in range(length):
    password += random.choice(characters)


# Display password
print("Generated Password:", password)