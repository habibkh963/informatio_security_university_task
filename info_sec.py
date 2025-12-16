def additive_encrypt(text, key):
    result = ""
    for c in text.upper():
        if c.isalpha():
            result += chr((ord(c) - 65 + key) % 26 + 65)
        else:
            result += c
    return result


def additive_decrypt(text, key):
    return additive_encrypt(text, -key)


def additive_bruteforce(cipher):
    for key in range(26):
        print(f"Key {key}: {additive_decrypt(cipher, key)}")

# Multiplicative Cipher Functions
def mod_inverse(k):
    for i in range(26):
        if (k * i) % 26 == 1:
            return i
    return None


def multiplicative_encrypt(text, key):
    result = ""
    for c in text.upper():
        if c.isalpha():
            result += chr((ord(c) - 65) * key % 26 + 65)
        else:
            result += c
    return result


def multiplicative_decrypt(text, key):
    inv = mod_inverse(key)
    if inv is None:
        raise ValueError("No inverse for this key")
    return multiplicative_encrypt(text, inv)
def autokey_encrypt(plain, key):
    plain = plain.upper()
    key = key.upper()
    keystream = key + plain[:-1]

    cipher = ""
    for p, k in zip(plain, keystream):
        cipher += chr((ord(p)-65 + ord(k)-65) % 26 + 65)
    return cipher
def autokey_decrypt(cipher, key):
    cipher = cipher.upper()
    key = key.upper()
    plain = ""

    for i in range(len(cipher)):
        k = key if i == 0 else plain[i-1]
        p = (ord(cipher[i]) - ord(k)) % 26
        plain += chr(p + 65)
    return plain


def vigenere_encrypt(plain, key):
    plain = plain.upper()
    key = key.upper()
    cipher = ""

    for i in range(len(plain)):
        if plain[i].isalpha():
            cipher += chr((ord(plain[i]) - 65 + ord(key[i % len(key)]) - 65) % 26 + 65)
        else:
            cipher += plain[i]
    return cipher


def vigenere_decrypt(cipher, key):
    cipher = cipher.upper()
    key = key.upper()
    plain = ""

    for i in range(len(cipher)):
        if cipher[i].isalpha():
            plain += chr((ord(cipher[i]) - 65 - (ord(key[i % len(key)]) - 65)) % 26 + 65)
        else:
            plain += cipher[i]
    return plain


def main():
    print("===== ADDITIVE CIPHER =====")
    plain = "HELLO WORLD"
    key_add = 3

    enc = additive_encrypt(plain, key_add)
    dec = additive_decrypt(enc, key_add)

    print("Plain :", plain)
    print("Key   :", key_add)
    print("Enc   :", enc)
    print("Dec   :", dec)

    print("\n===== MULTIPLICATIVE CIPHER =====")
    key_mul = 5

    enc = multiplicative_encrypt(plain, key_mul)
    dec = multiplicative_decrypt(enc, key_mul)

    print("Plain :", plain)
    print("Key   :", key_mul)
    print("Enc   :", enc)
    print("Dec   :", dec)

    print("\n===== AUTOKEY CIPHER =====")
    key_auto = "K"

    enc = autokey_encrypt(plain.replace(" ", ""), key_auto)
    dec = autokey_decrypt(enc, key_auto)

    print("Plain :", plain.replace(" ", ""))
    print("Key   :", key_auto)
    print("Enc   :", enc)
    print("Dec   :", dec)

    print("\n===== VIGENERE CIPHER =====")
    key_vig = "KEY"

    enc = vigenere_encrypt(plain, key_vig)
    dec = vigenere_decrypt(enc, key_vig)

    print("Plain :", plain)
    print("Key   :", key_vig)
    print("Enc   :", enc)
    print("Dec   :", dec)

    print("\n===== ADDITIVE BRUTE FORCE =====")
    additive_bruteforce(additive_encrypt("HELLO", 3))

    # print("\n===== MULTIPLICATIVE BRUTE FORCE =====")
    # multiplicative_bruteforce(multiplicative_encrypt("HELLO", 5))


if __name__ == "__main__":
    main()
