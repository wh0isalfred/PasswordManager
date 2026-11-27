import secrets
import string


def generate_password(use_uppercase=True, use_lowercase=True, use_numbers=True, use_symbols=True, length=16):

    #Defining character set
    characters = ''
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_lowercase:
        characters += string.ascii_lowercase
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    if not characters:
        raise ValueError("At least one character type must be selected.")
    if not (8 <= length <= 100):
        raise ValueError("Length must be between 8 and 100.")

    #Generating the password. 
    while True:
        generated_password = ''
        for _ in range(length):
            selected_characters = secrets.choice(characters)
            generated_password += selected_characters
        #validate password
        if verify_password(generated_password,use_uppercase,use_lowercase,use_numbers,use_symbols):
            return generated_password


def verify_password(password, use_uppercase, use_lowercase, use_numbers, use_symbols):

    has_uppercase = False
    has_lowercase = False
    has_number = False
    has_symbol = False

    for char in password:
        if char.isupper():
            has_uppercase = True
        elif char.islower():
            has_lowercase = True
        elif char.isdigit():
            has_number = True
        elif char in string.punctuation:
            has_symbol = True

    if use_uppercase and not has_uppercase:
        return False

    if use_lowercase and not has_lowercase:
        return False

    if use_numbers and not has_number:
        return False

    if use_symbols and not has_symbol:
        return False

    return True


if __name__ == "__main__":
    print(generate_password())