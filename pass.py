import random
import string

# function to make a random password
def make_password(length=8):
    chars = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(chars) for _ in range(length))
    return password

# example: generate a 12-character password
print("Your password:", make_password(12))
