import os
from datetime import datetime

HISTORY_FILE = "history.txt"
OUTPUT_FILE = "messages.txt"
1

# Caesar Cipher Function
def caesar_cipher(text, shift, mode):
    result = ""
    
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += char

    return result
   
def rot13(text):
    return caesar_cipher(text, 13, "encrypt")

 

# Save Message to File
def save_to_file(message):
    try:
        with open(OUTPUT_FILE, "a") as file:
            file.write(message + "\n")
        print("Message saved successfully.")
    except Exception as e:
        print("Error saving file:", e)


# Log History
def log_history(operation, original, result, shift):
    with open(HISTORY_FILE, "a") as file:
        file.write(
            f"{datetime.now()} | {operation.upper()} | Shift:{shift}\n"
            f"Original: {original}\n"
            f"Result: {result}\n"
            f"{'-'*50}\n"
        )


# View History
def view_history():
    if not os.path.exists(HISTORY_FILE):
        print("\nNo history available.\n")
        return

    with open(HISTORY_FILE, "r") as file:
        print("\n===== HISTORY =====")
        print(file.read())


# Input Validation
def get_shift():
    while True:
        try:
            shift = int(input("Enter shift value (1-25): "))
            if 1 <= shift <= 25:
                return shift
            else:
                print("Shift must be between 1 and 25.")
        except ValueError:
            print("Please enter a valid number.")


# Encrypt Function
def encrypt_message():
    text = input("Enter text to encrypt: ").strip()

    if not text:
        print("Input cannot be empty.")
        return

    shift = get_shift()

    encrypted = caesar_cipher(text, shift, "encrypt")

    print("\nEncrypted Message:")
    print(encrypted)

    save_to_file(encrypted)
    log_history("encrypt", text, encrypted, shift)


# Decrypt Function
def decrypt_message():
    text = input("Enter text to decrypt: ").strip()

    if not text:
        print("Input cannot be empty.")
        return

    shift = get_shift()

    decrypted = caesar_cipher(text, shift, "decrypt")

    print("\nDecrypted Message:")
    print(decrypted)

    save_to_file(decrypted)
    log_history("decrypt", text, decrypted, shift)

#rot13
def rot13_message():
    text = input("Enter text for ROT13: ").strip()

    if not text:
        print("Input cannot be empty.")
        return

    result = rot13(text)

    print("\nROT13 Result:")
    print(result)

    save_to_file(result)
    log_history("ROT13", text, result, 13)

# Main Menu
def main():
    while True:
        print("\n===== CAESAR CIPHER APPLICATION =====")
        print("1. Encrypt Message")
        print("2. Decrypt Message")
        print("3. eot13 Encrypt/Decrypt")
        print("4. View History")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            encrypt_message()

        elif choice == "2":
            decrypt_message()
            
        elif choice == "3":
            rot13_message()

        elif choice == "4":
            view_history()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    main()
    