import time
from datetime import datetime

# Simple in-memory "database" of users
USERS_DB = {
    "alice": "password123",
    "bob": "mypassword"
}

# Hardcoded OTP for demo; in real scenarios, generate and send a unique OTP per login
CURRENT_OTP = "432689"

def log_unauthorized_attempt(user, reason):
    # Log unauthorized attempts to a file
    with open("unauthorized_login.log", "a") as log:
        log.write(f"{datetime.now()} | User: {user} | Reason: {reason}\n")

def authenticate(username, password):
    # Verify username and password (for demo)
    if USERS_DB.get(username) == password:
        return True
    else:
        log_unauthorized_attempt(username, "Wrong password")
        return False

def otp_verification(username, user_otp):
    # Verify the OTP
    if user_otp == CURRENT_OTP:
        print("Access granted!")
        return True
    else:
        print("OTP incorrect. Unauthorized login attempt detected.")
        log_unauthorized_attempt(username, "Invalid OTP")
        return False

def main():
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    if authenticate(username, password):
        print("Password correct. OTP sent to your device!")
        user_otp = input("Enter the OTP: ")
        if not otp_verification(username, user_otp):
            print("Login failed due to invalid OTP.")
    else:
        print("Login failed due to invalid credentials.")

if _name_ == "_main_":
    main()
