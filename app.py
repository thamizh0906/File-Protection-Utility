import os
import base64
import hashlib
import getpass
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


def generate_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000
    )
    return base64.urlsafe_b64encode(
        kdf.derive(password.encode())
    )


def encrypt_file():
    path = input("Enter file path: ")
    password = getpass.getpass("Enter password: ")

    try:
        salt = os.urandom(16)
        key = generate_key(password, salt)
        cipher = Fernet(key)

        with open(path, "rb") as file:
            data = file.read()

        encrypted = cipher.encrypt(data)

        with open(path + ".enc", "wb") as file:
            file.write(salt + encrypted)

        print("File encrypted successfully!")

    except Exception as e:
        print("Error:", e)


def decrypt_file():
    path = input("Enter encrypted file path: ")
    password = getpass.getpass("Enter password: ")

    try:
        with open(path, "rb") as file:
            content = file.read()

        salt = content[:16]
        encrypted = content[16:]

        key = generate_key(password, salt)
        cipher = Fernet(key)
        decrypted = cipher.decrypt(encrypted)

        output = path[:-4] if path.endswith(".enc") else path + ".dec"

        with open(output, "wb") as file:
            file.write(decrypted)

        print("File decrypted successfully!")

    except InvalidToken:
        print("Wrong password! Decryption failed.")

    except Exception as e:
        print("Error:", e)


while True:
    print("\n===== FILE PROTECTION UTILITY =====")
    print("1. Encrypt File")
    print("2. Decrypt File")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        encrypt_file()
    elif choice == "2":
        decrypt_file()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
