import secrets
import string
import random

length = int(input("Enter password length: "))

password = [
    secrets.choice(string.ascii_uppercase),
    secrets.choice(string.ascii_lowercase),
    secrets.choice(string.digits),
    secrets.choice(string.punctuation)
]

all_characters = (
    string.ascii_letters +
    string.digits +
    string.punctuation
)

for _ in range(length - 4):
    password.append(secrets.choice(all_characters))

random.shuffle(password)

print("Generated Password:", "".join(password))