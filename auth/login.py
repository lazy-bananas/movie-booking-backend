from auth.captcha import captcha
from db.connection import get_db_cursor
import bcrypt

def login():
    print("\n------ LOGIN ------")
    user_name = input("Enter your username: ").strip()
    password = input("Password: ").strip()

    with get_db_cursor() as csr:
        if csr is None:
            return None

        csr.execute("SELECT password, username FROM users WHERE username=%s", (user_name,))
        user_data = csr.fetchone()

        if user_data:
            stored_password = user_data[0]
            # Verify password using bcrypt
            if bcrypt.checkpw(password.encode('utf-8'), stored_password.encode('utf-8')):
                print("Credentials verified.")
                print("Enter Captcha to complete login process.")
                if captcha():
                    return user_data[1]
                else:
                    print("Login failed due to wrong captcha.")
            else:
                print("Invalid credentials. Please try again.")
        else:
            print("Invalid credentials. Please try again.")
    return None