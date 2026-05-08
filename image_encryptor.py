from PIL import Image


def encrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[x, y] = (r, g, b)

    encrypted_path = "encrypted_image.png"
    img.save(encrypted_path)

    print(f"Encrypted image saved as {encrypted_path}")


def decrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[x, y] = (r, g, b)

    decrypted_path = "decrypted_image.png"
    img.save(decrypted_path)

    print(f"Decrypted image saved as {decrypted_path}")


print("=== Image Encryption Tool ===")

choice = input("Type 'e' to Encrypt or 'd' to Decrypt: ").lower()

image_path = input("Enter image filename: ")
key = int(input("Enter secret key (0-255): "))

if choice == 'e':
    encrypt_image(image_path, key)

elif choice == 'd':
    decrypt_image(image_path, key)

else:
    print("Invalid choice!")