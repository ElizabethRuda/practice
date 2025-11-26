"""
Week 7 - Secure Authentication System
CST1510 Programming for Data Communication and Networks

Command-line app that lets users register and log in securely.
- Passwords are hashed with bcrypt (with automatic salting)
- User data is stored in a text file: users.txt
"""

import os
import bcrypt

# -----------------------------
# Configuration
# -----------------------------

USER_DATA_FILE = "users.txt"


# -----------------------------
# Core Security Functions
# -----------------------------

def hash_password(plain_text_password: str) -> str:
    """
    Hashes a password using bcrypt with automatic salt generation.

    Args:
        plain_text_password (str): The plaintext password to hash.

    Returns:
        str: The hashed password as a UTF-8 string.
    """
    # Encode the password to bytes (bcrypt works with bytes)
    password_bytes = plain_text_password.encode("utf-8")

    # Generate a salt using bcrypt
    salt = bcrypt.gensalt()

    # Hash the password using bcrypt
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)

    # Decode hash back to string so we can store it in a text file
    return hashed_bytes.decode("utf-8")


def verify_password(plain_text_password: str, hashed_password: str) -> bool:
    """
    Verifies a plaintext password against a stored bcrypt hash.

    Args:
        plain_text_password (str): The password to verify.
        hashed_password (str): The stored hash to check against.

    Returns:
        bool: True if the password matches, False otherwise.
    """
    # Encode both plaintext and stored hash to bytes
    password_bytes = plain_text_password.encode("utf-8")
    hashed_bytes = hashed_password.encode("utf-8")

    # bcrypt.checkpw handles extracting the salt and comparing
    return bcrypt.checkpw(password_bytes, hashed_bytes)


# -----------------------------
# User Data Helpers
# -----------------------------

def user_exists(username: str) -> bool:
    """
    Checks if a username already exists in the user database.

    Args:
        username (str): The username to check.

    Returns:
        bool: True if the user exists, False otherwise.
    """
    # If file doesn't exist yet, there are no users
    if not os.path.exists(USER_DATA_FILE):
        return False

    with open(USER_DATA_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # Support both formats:
            #   username,hash
            #   username,hash,role
            parts = line.split(",", 2)
            stored_username = parts[0].strip()
            if stored_username == username:
                return True

    return False


def register_user(username: str, password: str, role: str = "user") -> bool:
    """
    Registers a new user by hashing their password and storing credentials.

    Args:
        username (str): The username for the new account.
        password (str): The plaintext password to hash and store.
        role (str): Optional role (user/admin/analyst). Defaults to "user".

    Returns:
        bool: True if registration successful, False if username already exists.
    """
    # Check if the username already exists
    if user_exists(username):
        print(f"Error: Username '{username}' already exists.")
        return False

    # Hash the password
    hashed_password = hash_password(password)

    # Append the new user to the file
    # Format: username,hashed_password,role
    with open(USER_DATA_FILE, "a", encoding="utf-8") as f:
        f.write(f"{username},{hashed_password},{role}\n")

    print(f"Success: User '{username}' registered successfully!")
    return True


def login_user(username: str, password: str) -> bool:
    """
    Authenticates a user by verifying their username and password.

    Args:
        username (str): The username to authenticate.
        password (str): The plaintext password to verify.

    Returns:
        bool: True if authentication successful, False otherwise.
    """
    # Handle the case where no users are registered yet
    if not os.path.exists(USER_DATA_FILE):
        print("Error: No users registered yet.")
        return False

    with open(USER_DATA_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # Support both 2-field and 3-field formats
            parts = line.split(",", 2)
            stored_username = parts[0].strip()
            stored_hash = parts[1].strip()

            if stored_username == username:
                # If username matches, verify the password
                if verify_password(password, stored_hash):
                    print(f"Success: Welcome, {username}!")
                    return True
                else:
                    print("Error: Invalid password.")
                    return False

    # If we reach here, the username was not found
    print("Error: Username not found.")
    return False


# -----------------------------
# Input Validation
# -----------------------------

def validate_username(username: str):
    """
    Validates username format.

    Args:
        username (str): The username to validate.

    Returns:
        tuple: (bool, str) – (is_valid, error_message)
    """
    if len(username) < 3 or len(username) > 20:
        return False, "Username must be between 3 and 20 characters."

    if not username.isalnum():
        return False, "Username must contain only letters and numbers."

    return True, ""


def validate_password(password: str):
    """
    Validates password strength.

    Args:
        password (str): The password to validate.

    Returns:
        tuple: (bool, str) – (is_valid, error_message)
    """
    if len(password) < 6 or len(password) > 50:
        return False, "Password must be between 6 and 50 characters."

    if not any(c.islower() for c in password):
        return False, "Password must include at least one lowercase letter."

    if not any(c.isupper() for c in password):
        return False, "Password must include at least one uppercase letter."

    if not any(c.isdigit() for c in password):
        return False, "Password must include at least one digit."

    special_chars = "!@#$%^&*()-_=+[]{};:,.<>?/\\|`~\"'"
    if not any(c in special_chars for c in password):
        return False, "Password must include at least one special character."

    return True, ""


# -----------------------------
# Optional: Password strength indicator
# (Challenge 1 from workshop – not required for basic lab)
# -----------------------------

def check_password_strength(password: str) -> str:
    """
    Evaluates password strength.

    Returns:
        str: "Weak", "Medium", or "Strong"
    """
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1

    special_chars = "!@#$%^&*()-_=+[]{};:,.<>?/\\|`~\"'"
    if any(c in special_chars for c in password):
        score += 1

    if score <= 3:
        return "Weak"
    elif score <= 5:
        return "Medium"
    else:
        return "Strong"


# -----------------------------
# CLI Interface
# -----------------------------

def display_menu():
    """Displays the main menu options."""
    print("\n" + "=" * 50)
    print(" MULTI-DOMAIN INTELLIGENCE PLATFORM")
    print(" Secure Authentication System")
    print("=" * 50)
    print("\n[1] Register a new user")
    print("[2] Login")
    print("[3] Exit")
    print("=" * 50)


def main():
    """Main program loop."""
    print("\nWelcome to the Week 7 Authentication System!")

    while True:
        display_menu()
        choice = input("\nPlease select an option (1–3): ").strip()

        if choice == "1":
            # Registration flow
            print("\n—— USER REGISTRATION ——")
            username = input("Enter a username: ").strip()

            # Validate username
            is_valid, error_msg = validate_username(username)
            if not is_valid:
                print(f"Error: {error_msg}")
                continue

            password = input("Enter a password: ").strip()

            # Validate password
            is_valid, error_msg = validate_password(password)
            if not is_valid:
                print(f"Error: {error_msg}")
                continue

            # Confirm password
            password_confirm = input("Confirm password: ").strip()
            if password != password_confirm:
                print("Error: Passwords do not match.")
                continue

            # (Optional) show strength
            strength = check_password_strength(password)
            print(f"Password strength: {strength}")

            # Register the user
            register_user(username, password)

        elif choice == "2":
            # Login flow
            print("\n—— USER LOGIN ——")
            username = input("Enter your username: ").strip()
            password = input("Enter your password: ").strip()

            # Attempt login
            if login_user(username, password):
                print("\nYou are now logged in.")
                print("(In a real application, you would now access the dashboard.)")
                # Optional: pause before returning to menu
                input("\nPress Enter to return to main menu...")

        elif choice == "3":
            # Exit
            print("\nThank you for using the authentication system.")
            print("Exiting...")
            break

        else:
            print("\nError: Invalid option. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()

