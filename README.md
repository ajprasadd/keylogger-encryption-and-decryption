# 🔑 Python Keylogger with Encryption & Decryption

This project is a **Python-based keylogger** that captures keystrokes and **encrypts** them for secure storage.  
it provides a key to decrypt the file  
It also provides a **decryption script** to recover and read the logged keystrokes using hashkey.  

This project is created **only for educational and research purposes** to demonstrate how logging and encryption mechanisms work in Python.

---

⚠️ Disclaimer
This software is developed purely for **academic learning**.  
- Do **NOT** use it for spying, stealing credentials, or unauthorized monitoring.  
- Unauthorized usage is **illegal** and may result in severe legal consequences.  
- The author is **not responsible** for any misuse.  

---

 🚀 Features
- Logs keystrokes using the `pynput` library.  
- Generates a unique **encryption key** using `cryptography.Fernet`.  
- Stores keystrokes in **encrypted format** inside a log file.  
- Provides a decryption script to recover original keystrokes.  
- Demonstrates practical use of file handling, encryption, and keyboard monitoring in Python.  

---

🔄 How This Project WorksThis project has two main parts:
Keylogger with Encryption (keylogger.py)
Decryption Script (decrypt.py)

1️⃣ Keylogger Phase (Encryption)
    Start the keylogger
    Run python keylogger.py.
    It begins listening to your keyboard using the pynput library.
    Generate Encryption Key
    The script checks if an encryption_key.key file exists.
    If not, it creates one using cryptography.Fernet.
    This key is required later to decrypt the logs.
    Capture Keystrokes
    Every key pressed on the keyboard is captured.
    Normal letters, numbers, and special keys are detected.
    Encrypt Keystroke
    Instead of saving raw text, keystrokes are encrypted using the Fernet key.
    Encrypted text looks like random characters (e.g., gAAAAABlZ...)
    Save Encrypted Logs
    Encrypted keystrokes are written into a file (e.g., log.enc).
    This prevents anyone from reading the logs without the decryption key.

2️⃣ Decryption Phase (decrypt.py)
    Load Encryption Key
    The decryption script reads the same encryption_key.key.
    Read Encrypted Log FileIt opens the file containing the encrypted keystrokes (log.enc).
    Decrypt the Data
    Using the stored key, the encrypted content is decrypted back into readable keystrokes.
    Output Results
    The original keystrokes are either:
    Printed on the console, OR
    Saved into a readable .txt file (like decrypted_log.txt).
