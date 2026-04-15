import random
import string

def generate_password(length, use_letters, use_digits, use_symbols):
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    char_pool = ""

    if use_letters:
        char_pool += letters
    if use_digits:
        char_pool += digits
    if use_symbols:
        char_pool += symbols

    if not char_pool:
        return None

    password = ''.join(random.choice(char_pool) for _ in range(length))
    return password


def check_strength(password):
    strength = 0

    if any(c.islower() for c in password):
        strength += 1
    if any(c.isupper() for c in password):
        strength += 1
    if any(c.isdigit() for c in password):
        strength += 1
    if any(c in string.punctuation for c in password):
        strength += 1
    if len(password) >= 12:
        strength += 1

    if strength <= 2:
        return "Weak ❌"
    elif strength == 3 or strength == 4:
        return "Medium ⚠️"
    else:
        return "Strong 💪"


def main():
    print("🔐 PASSWORD GENERATOR 🔐")

    try:
        length = int(input("Enter password length: "))
    except ValueError:
        print("❌ Please enter a valid number!")
        return

    use_letters = input("Include letters? (yes/no): ").lower() == 'yes'
    use_digits = input("Include digits? (y/n): ").lower() == 'yes'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'yes'

    password = generate_password(length, use_letters, use_digits, use_symbols)

    if password is None:
        print("❌ Error: Select at least one character type!")
        return

    print("\n✅ Generated Password:", password)

    strength = check_strength(password)
    print("🔎 Strength:", strength)


if __name__ == "__main__":
    main()