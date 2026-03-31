def caesar_encrypt(text, shift=7):
    """
    Perform Caesar cipher encryption.
    Only alphabetic characters are shifted.
    """
    result = ""

    for ch in text:
        if ch.isalpha():
            base = ord("A")
            c = (ord(ch.upper()) - base + shift) % 26
            result += chr(c + base)
        else:
            result += ch

    return result


def caesar_hash(text, shift=7, mod=10**9 + 7):
    """
    Generate a hash using Caesar transformation + rolling hash.
    """
    hash_val = 0

    for i, ch in enumerate(text.upper()):
        if ch.isalpha():
            p = ord(ch) - ord("A")
            c = (p + shift) % 26
            hash_val = (hash_val * 31 + (c + i)) % mod

    return hash_val


def modify_text(text):
    """
    Modify last character slightly to test sensitivity.
    """
    if len(text) == 0:
        return text

    last = text[-1]

    if last.isalpha():
        new_char = chr((ord(last.upper()) - 65 + 1) % 26 + 65)
        return text[:-1] + new_char
    else:
        return text + "A"


def main():
    # Input plaintext
    plaintext = input("Enter plaintext: ")

    # Step 1: Caesar encryption
    cipher = caesar_encrypt(plaintext)

    # Step 2: Hash generation
    hash_val = caesar_hash(plaintext)

    print("\n--- Original Data ---")
    print("Plaintext :", plaintext)
    print("Ciphertext:", cipher)
    print("Hash value:", hash_val)

    # Step 3: Modify plaintext
    modified = modify_text(plaintext)

    # Step 4: Recompute cipher and hash
    cipher_mod = caesar_encrypt(modified)
    hash_mod = caesar_hash(modified)

    print("\n--- Modified Data ---")
    print("Plaintext :", modified)
    print("Ciphertext:", cipher_mod)
    print("Hash value:", hash_mod)

    # Step 5: Verification
    print("\n--- Verification ---")

    if plaintext == modified:
        print("No change in input")
    else:
        # Check ciphertext and hash change
        cipher_changed = cipher != cipher_mod
        hash_changed = hash_val != hash_mod

        print("Ciphertext changed:", "YES" if cipher_changed else "NO")
        print("Hash value changed:", "YES" if hash_changed else "NO")

        if not cipher_changed:
            print("Warning: Ciphertext did not change (unexpected)")

        if not hash_changed:
            print("Warning: Hash collision occurred")


if __name__ == "__main__":
    main()
