# 🔐 Phrase Encryption System

A **Python-based matrix encryption system** that encrypts and decrypts image-based messages using matrix transformations, binary encoding, and shift cryptography.

---

## 🚀 Overview

This project simulates a secure messaging system where letters are represented as binary image matrices. Messages are built by combining these matrices and then encrypted using a series of matrix operations and cryptographic transformations.

The system supports:
- binary-to-string encryption
- matrix rotations
- matrix flipping
- shift-based encryption/decryption
- interactive message creation and decoding

This project demonstrates practical applications of:
- matrix manipulation
- algorithmic transformations
- modular programming
- encryption logic

---

## ✨ Features

- Create image-based messages using binary matrices
- Combine matrices to form words and phrases
- Encrypt and decrypt messages
- Rotate matrices by 90 degrees
- Flip matrices horizontally or vertically
- Convert binary matrices into encrypted string matrices
- Apply shift-based cryptography
- Interactive command-line messaging system
- Secret message solver functionality

---

## 🧠 Key Concepts

- Matrix operations
- Nested lists
- Cryptography fundamentals
- Binary encoding
- File modularization
- Data transformations
- Algorithmic problem solving
- Interactive command-line systems

---

## 🔒 Encryption Methods

### 🔄 Matrix Rotation
Rotate matrices by 90-degree increments to transform message structure.

### ↔️ Matrix Flipping
Flip matrices horizontally or vertically to alter image orientation.

### 🔤 Binary-to-String Conversion
Convert binary matrices into character matrices before encryption.

### 🔑 Shift Encryption
Apply ASCII-based shift encryption to obscure message contents.

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/yuvraj-kapoor/phrase-encryption-system.git
```

2. Navigate into the project folder:

```bash
cd phrase-encryption-system
```

3. Run the program:

```bash
python driver.py
```

---

## 🧪 Sample Workflow

```text
Append Letter: 0
View Message: 1
Encrypt Message: 2
Invert Binary Values: 3
Send Message: 4
View Inbox: 5
Decrypt Inbox: 6
Solve Mystery Message: 7
Quit: 8
```

Example encryption options:

```text
Convert to Str: 0
Rotate 90 degrees: 1
Flip: 2
Shift Encryption: 3
View Message: 4
Finished: 5
```

---

## 📂 Project Structure

```text
├── encryption.py      # Core encryption and matrix functions
├── constants.py       # Encryption constants and configuration
├── letters.py         # Binary matrix representations of letters
├── driver.py          # Interactive messaging system
├── README.md
```

---

## ⏱ Time Complexity

| Operation | Complexity |
|---|---|
| Matrix Validation | O(n) |
| Matrix Rotation | O(n²) |
| Matrix Flipping | O(n²) |
| Shift Encryption | O(n²) |
| Message Combination | O(n) |

---

## 📌 Notes

- Developed as part of a university computer science assignment.
- Focused on matrix manipulation and encryption logic.
- Demonstrates practical applications of nested lists and algorithmic transformations.
- Emphasizes modular programming and clean function design.

---

## 🔮 Future Improvements

- GUI implementation
- Image export functionality
- Stronger cryptographic algorithms
- Real-time messaging support
- Custom encryption keys
- Animated matrix visualizations

---

## 👨‍💻 Author

**Yuvraj Kapoor**  
Computer Science Student
