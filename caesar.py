# caesar cipher
def caesar_encrypt(text, shift=7):
    result = ""
    for ch in text:
        if ch.isalpha():
            c = (ord(ch.upper()) - 65 + shift) % 26
            result += chr(c + 65)
        else:
            result += ch
    return result


def caesar_decrypt(text, shift=7):
    result = ""
    for ch in text:
        if ch.isalpha():
            p = (ord(ch.upper()) - 65 - shift) % 26
            result += chr(p + 65)
        else:
            result += ch
    return result


# hash function
def caesar_hash(text, shift=7, mod=10**9 + 7):
    h = 0
    for i, ch in enumerate(text.upper()):
        if ch.isalpha():
            c = (ord(ch) - 65 + shift) % 26
            h = (h * 31 + (c + i)) % mod
    return h


# modify input for testing
def modify_text(text):
    if not text:
        return text
    last = text[-1]
    if last.isalpha():
        new_char = chr((ord(last.upper()) - 65 + 1) % 26 + 65)
        return text[:-1] + new_char
    return text + "A"


# test script
def test_round_trip(text):
    print("\n===== ROUND TRIP TEST =====")

    cipher = caesar_encrypt(text)

    h_val = caesar_hash(text)

    decrypted = caesar_decrypt(cipher)

    print("Plaintext :", text)
    print("Ciphertext:", cipher)
    print("Hash      :", h_val)
    print("Decrypted :", decrypted)

    if decrypted == text.upper():
        print("Round-trip: PASS")
    else:
        print("Round-trip: FAIL")


# main program
def main():
    plaintext = input("Enter plaintext: ")

    cipher = caesar_encrypt(plaintext)

    hash_val = caesar_hash(plaintext)

    print("\n--- Original ---")
    print("Plaintext :", plaintext)
    print("Ciphertext:", cipher)
    print("Hash      :", hash_val)

    modified = modify_text(plaintext)

    cipher_mod = caesar_encrypt(modified)
    hash_mod = caesar_hash(modified)

    print("\n--- Modified ---")
    print("Plaintext :", modified)
    print("Ciphertext:", cipher_mod)
    print("Hash      :", hash_mod)

    print("\n--- Verification ---")
    if plaintext != modified:
        print("Cipher changed:", "YES" if cipher != cipher_mod else "NO")
        print("Hash changed  :", "YES" if hash_val != hash_mod else "NO")

    test_round_trip(plaintext)


if __name__ == "__main__":
    main()
