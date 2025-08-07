# PASSWORD GENERATOR


import random
import string

def generate_password(length):
    # Define possible characters: letters, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    # Generate password using random choices
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("Welcome to the Password Generator!")
    
    # Get user input for password length
    try:
        length = int(input("Enter the desired password length: "))
        if length < 4:
            print("Password length should be at least 4 characters for better security.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return
    
    # Generate and display password
    password = generate_password(length)
    print(f"\nYour generated password is:\n{password}")

# Run the program
if __name__ == "__main__":
    main()
