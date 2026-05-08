# Image Encryption Tool

## Overview
This project is a simple Image Encryption Tool developed using Python and the Pillow library.

The tool encrypts and decrypts images by manipulating pixel values using a secret key. It demonstrates basic image encryption techniques and pixel-level operations.

---

## Features
- Encrypt images using pixel manipulation
- Decrypt encrypted images
- User-defined secret key
- Supports PNG and JPEG images
- Simple command-line interface

---

## Technologies Used
- Python
- Pillow (PIL)

---

## How It Works
The program modifies RGB pixel values using a secret key.

### Encryption
Each pixel value is shifted using the secret key.

### Decryption
The same secret key restores the original image.

---

## Files Included
- `image_encryptor.py` → Main Python program
- `sample.jpeg` → Original image
- `encrypted_image.png` → Encrypted output image
- `decrypted_image.png` → Restored image after decryption

---

## Run the Program

Install Pillow:
```bash
pip install pillow
```

Run:
```bash
python3 image_encryptor.py
```

---

## Author
Aruna Sri
B.Tech CSE (Cyber Security)
GITAM University
