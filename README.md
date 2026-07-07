# 🔐 Caesar Cipher Application

A Python-based command-line application that implements the **Caesar Cipher** encryption technique. The program allows users to encrypt and decrypt messages using a custom shift value, perform **ROT13** encoding/decoding, save processed messages, and maintain a history of all operations.

---

## 📖 Features

- Encrypt text using the Caesar Cipher algorithm
- Decrypt encrypted messages
- ROT13 encryption and decryption
- Input validation for shift values
- Save encrypted/decrypted messages to a text file
- View encryption and decryption history
- Simple and user-friendly command-line interface

---




## 📂 Project Structure

```
Caesar-Cipher/
│
├── Caesar Cipher.py     # Main application
├── messages.txt         # Stores encrypted/decrypted messages
├── history.txt          # Stores operation history
├── README.md
```

---



## ▶️ Running the Application

The application displays the following menu:

```
===== CAESAR CIPHER APPLICATION =====

1. Encrypt Message
2. Decrypt Message
3. ROT13 Encrypt/Decrypt
4. View History
5. Exit
```

---

## 🔒 Encrypting a Message

1. Select **Option 1**.
2. Enter the message you want to encrypt.
3. Enter a shift value between **1 and 25**.
4. The encrypted message is displayed and automatically saved to **messages.txt**.

Example:

```
Input:
HELLO

Shift:
3

Output:
KHOOR
```

---

## 🔓 Decrypting a Message

1. Select **Option 2**.
2. Enter the encrypted message.
3. Enter the shift value originally used for encryption.
4. The original message will be displayed.

Example:

```
Input:
KHOOR

Shift:
3

Output:
HELLO
```

---

## 🔄 ROT13

ROT13 is a Caesar Cipher with a fixed shift of **13**.

Choose **Option 3** to automatically encode or decode a message.

Example:

```
Input:
HELLO

Output:
URYYB
```

Running ROT13 again on the output restores the original message.

---

## 📝 History Log

Every encryption, decryption, and ROT13 operation is automatically recorded in:

```
history.txt
```

Each log entry includes:

- Date and time
- Operation performed
- Shift value
- Original message
- Result

Example:

```
2026-06-18 14:25:13
ENCRYPT | Shift:3

Original:
HELLO

Result:
KHOOR
--------------------------------------------------
```

---

## 💾 Saved Messages

All processed messages are stored in:

```
messages.txt
```

This allows users to keep a record of encrypted and decrypted messages.

---

## 🔐 How It Works

The Caesar Cipher works by shifting each alphabetical character by a specified number of positions in the alphabet.

For example, using a shift of **3**:

```
A → D
B → E
C → F
...
X → A
Y → B
Z → C
```

The program:

1. Accepts user input.
2. Validates the shift value.
3. Encrypts or decrypts alphabetic characters.
4. Preserves spaces, punctuation, and numbers.
5. Saves the output and logs the operation.

---

## 📌 Requirements


No external libraries are required because the project only uses Python's built-in modules.

---

## ⚠️ Notes

- Shift values must be between **1 and 25**.
- Only alphabetic characters are shifted.
- Numbers, spaces, and punctuation remain unchanged.
- ROT13 always uses a shift value of **13**.

---



