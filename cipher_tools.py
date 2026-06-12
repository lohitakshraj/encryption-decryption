"""
Basic Encryption & Decryption Tool
Project 2 - DecodeLabs Industrial Training Kit
Author: Lohitaksh Raj
Batch: 2026
"""


def caesar_cipher(text: str, shift: int, mode: str = "encrypt") -> str:
    """
    Encrypts or decrypts text using the Caesar cipher.
    - text: the input string
    - shift: how many positions to shift (1-25)
    - mode: 'encrypt' or 'decrypt'
    """
    if mode == "decrypt":
        shift = -shift

    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            # Numbers, spaces, symbols stay unchanged
            result += char
    return result


def vigenere_cipher(text: str, key: str, mode: str = "encrypt") -> str:
    """
    Encrypts or decrypts text using the Vigenère cipher.
    Uses a keyword instead of a single shift number.
    """
    if not key.isalpha():
        raise ValueError("Vigenère key must contain only letters.")

    result = ""
    key = key.lower()
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 97
            if mode == "decrypt":
                shift = -shift

            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
            key_index += 1
        else:
            result += char
    return result


def print_banner():
    print("\n" + "=" * 50)
    print("   🔐  Lohitaksh_Raj Encryption & Decryption Tool")
    print("=" * 50)


def print_menu():
    print("\nChoose an option:")
    print("  1. Encrypt with Caesar Cipher")
    print("  2. Decrypt with Caesar Cipher")
    print("  3. Encrypt with Vigenère Cipher")
    print("  4. Decrypt with Vigenère Cipher")
    print("  5. Exit")


def main():
    print_banner()
    print(" Project 2 • Batch 2026 • Powered by Lohitaksh Raj\n")

    while True:
        print_menu()
        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "5":
            print("\n👋 Goodbye! Stay secure.\n")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("⚠  Invalid choice. Please pick 1-5.")
            continue

        text = input("Enter your text: ")
        if not text:
            print("⚠  Text cannot be empty.")
            continue

        try:
            if choice in {"1", "2"}:
                shift = int(input("Enter shift key (1-25): "))
                if not 1 <= shift <= 25:
                    print("⚠  Shift must be between 1 and 25.")
                    continue

                mode = "encrypt" if choice == "1" else "decrypt"
                result = caesar_cipher(text, shift, mode)

                print("\n" + "-" * 50)
                print(f" Original  : {text}")
                print(f" {mode.capitalize()}ed : {result}")
                print(f" Shift Key : {shift}")
                print("-" * 50)

            else:  # Vigenère
                key = input("Enter keyword (letters only): ").strip()
                if not key.isalpha():
                    print("⚠  Keyword must contain only letters.")
                    continue

                mode = "encrypt" if choice == "3" else "decrypt"
                result = vigenere_cipher(text, key, mode)

                print("\n" + "-" * 50)
                print(f" Original  : {text}")
                print(f" {mode.capitalize()}ed : {result}")
                print(f" Keyword   : {key}")
                print("-" * 50)

        except ValueError as e:
            print(f"⚠  Error: {e}")


if __name__ == "__main__":
    main()
