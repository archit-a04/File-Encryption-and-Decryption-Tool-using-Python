# File-Encryption-and-Decryption-Tool-using-Python
Developed a secure file encryption system using symmetric key cryptography to protect and restore files with user-defined keys.
# 🔐 File Encryption Tool

## 📌 Overview

This project is a **File Encryption and Decryption Tool** built using Python that secures files using symmetric key cryptography.

It allows users to:

* Encrypt files to protect sensitive data
* Decrypt files using a secret key

---

## 🚀 Features

* Secure file encryption and decryption
* Uses Fernet symmetric encryption (cryptography library)
* Key-based security system
* Supports multiple file types
* Simple command-line interface

---

## 🧠 How It Works

### 1. Key Generation

* A secret key is generated and stored in `secret.key`
* This key is required for both encryption and decryption

---

### 2. Encryption

* Reads file data
* Encrypts it using the secret key
* Overwrites the file with encrypted content

---

### 3. Decryption

* Reads encrypted file
* Decrypts using the same key
* Restores original file content

---

## 🛠️ Tech Stack

* Python
* Cryptography (Fernet)
* OS module

---

## 📂 Project Structure

```
project-folder/
│
├── encryption_tool.py
├── secret.key
└── README.md
```

---

## ▶️ How to Run

### 1. Install dependencies

```bash
pip install cryptography
```

### 2. Run the script

```bash
python encryption_tool.py
```

---

## 💡 Usage

1. Generate a key
2. Encrypt a file
3. Decrypt the file using the same key

---

## ⚠️ Important Notes

* Do not lose the secret key (cannot decrypt without it)
* Do not share the key publicly
* Backup important files before encryption

---

## 🔥 Future Improvements

* Add GUI interface (Tkinter/Streamlit)
* Password-based key generation
* Batch file encryption
* Cloud storage integration

---

## 📌 Conclusion

This project demonstrates practical implementation of cryptography concepts for securing files and provides a foundation for building advanced security tools.

---

## 👨‍💻 Author

Archit
