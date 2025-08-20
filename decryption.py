from cryptography.fernet import Fernet

# Load the encryption key
def load_key():
    with open("encryption_key.key", "rb") as key_file:
        return key_file.read()

def decrypt_log():
    key = load_key()
    cipher = Fernet(key)

    with open("keylogger_log.enc", "rb") as log_file:
        for line in log_file:
            try:
                decrypted_data = cipher.decrypt(line.strip())
                print(decrypted_data.decode(), end="")  # print decrypted text
            except Exception as e:
                print(f"\n[Error decrypting line] {e}")

if __name__ == "__main__":
    print("Decrypted keystrokes:\n")
    decrypt_log()
