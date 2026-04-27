pip install cryptography
from cryptography.fernet import Fernet
import os

# Generate and save a key
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("Key generated and saved as secret.key")

# Load the key
def load_key():
    return open("secret.key", "rb").read()

# Encrypt file
def encrypt_file(filename, key):
    f = Fernet(key)
    
    with open(filename, "rb") as file:
        file_data = file.read()
    
    encrypted_data = f.encrypt(file_data)
    
    with open(filename, "wb") as file:
        file.write(encrypted_data)
    
    print(f"{filename} encrypted successfully.")

# Decrypt file
def decrypt_file(filename, key):
    f = Fernet(key)
    
    with open(filename, "rb") as file:
        encrypted_data = file.read()
    
    try:
        decrypted_data = f.decrypt(encrypted_data)
        
        with open(filename, "wb") as file:
            file.write(decrypted_data)
        
        print(f"{filename} decrypted successfully.")
    except:
        print("Invalid key or file corrupted!")

# Menu-driven interface
def main():
    print("\n--- File Encryption Tool ---")
    print("1. Generate Key")
    print("2. Encrypt File")
    print("3. Decrypt File")
    
    choice = input("Enter your choice: ")

    if choice == '1':
        generate_key()
    
    elif choice == '2':
        filename = input("Enter file name to encrypt: ")
        if not os.path.exists(filename):
            print("File not found!")
            return
        key = load_key()
        encrypt_file(filename, key)
    
    elif choice == '3':
        filename = input("Enter file name to decrypt: ")
        if not os.path.exists(filename):
            print("File not found!")
            return
        key = load_key()
        decrypt_file(filename, key)
    
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
