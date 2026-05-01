from auth.captcha import captcha
from auth.validators import validate_email, validate_password, validate_phone
import mysql.connector as db
from db.connection import get_db_cursor
import bcrypt

def signup():
    print("\n------ SIGN UP ------")

    user_name = input("Create a username: ").strip()
    phone = input("Phone Number: ").strip()
    city = input("City: ").strip().title()
    state = input("State: ").strip().title()
    email = input("Enter your working email: ").strip()
    password = input("Password: ").strip()

    if not validate_email(email):
        print("Enter a valid email address.")
        return None

    if not validate_password(password):
        print("Password must be at least 5 characters long.")
        return None

    if not validate_phone(phone):
        print("Enter a valid phone number.")
        return None

    with get_db_cursor(commit=True) as csr:
        if csr is None:
            return None

        csr.execute("SELECT username FROM users WHERE username = %s", (user_name,))
        if csr.fetchone():
            print("This username is already taken. Try a different one.")
            return None

        print("Please verify CAPTCHA to continue.")
        if not captcha():
            print("CAPTCHA verification failed.")
            return None

        # Hash the password
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)

        try:
            csr.execute("INSERT INTO users (email, username, phone, city, state, password) VALUES (%s, %s, %s, %s, %s, %s)",
                        (email, user_name, phone, city, state, hashed_password.decode('utf-8')))
            print("Sign-up successful")
            return user_name
        except db.Error as e:
            print("Database error:", e)
            print("Signup failed. Please try again.\n")
            return None