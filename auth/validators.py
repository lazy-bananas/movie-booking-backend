def validate_email(email):
    return "@" in email and "." in email


def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10 and phone[0] != "0"

def validate_password(password):
    return len(password) >= 5