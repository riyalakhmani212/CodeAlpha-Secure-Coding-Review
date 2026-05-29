import hashlib

username = input("Enter username: ")
password = input("Enter password: ")

stored_username = "admin"

stored_password = hashlib.sha256(
    "StrongPassword123".encode()
).hexdigest()

entered_password = hashlib.sha256(
    password.encode()
).hexdigest()

if username == stored_username and entered_password == stored_password:
    print("Login successful")
else:
    print("Invalid login")