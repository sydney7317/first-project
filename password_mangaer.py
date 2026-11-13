import secrets
import string

def generate_password():

    characters = string.ascii_letters + string.digits + string.punctuation

    password =""
    for i in range(16):
        password += secrets.choice(characters)

    return password
print(generate_password())