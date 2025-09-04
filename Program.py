def caesar_cipher_encrypt(message, shift):
    encrypted = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            # Shift and wrap around alphabet using modulo
            encrypted += chr((ord(char) - base + shift) % 26 + base)
        else:
            encrypted += char  # Keep punctuation and spaces
    return encrypted

def caesar_cipher_decrypt(message, shift):
    return caesar_cipher_encrypt(message, -shift)  # Just reverse the shift

def main():
    print("=== Caesar Cipher Encryption/Decryption ===")
    choice = input("Do you want to (E)ncrypt or (D)ecrypt? ").strip().upper()

    if choice not in ['E', 'D']:
        print("Invalid choice. Please enter E or D.")
        return

    message = input("Enter your message: ")
    try:
        shift = int(input("Enter the shift value (e.g., 3): "))
    except ValueError:
        print("Shift must be an integer.")
        return

    if choice == 'E':
        result = caesar_cipher_encrypt(message, shift)
        print(f"Encrypted message: {result}")
    else:
        result = caesar_cipher_decrypt(message, shift)
        print(f"Decrypted message: {result}")

if __name__ == "__main__":
    main()
