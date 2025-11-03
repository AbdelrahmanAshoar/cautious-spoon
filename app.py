# Playfair Cipher Implementation (Encryption & Decryption)

def generate_key_matrix(keyword):
    # Remove duplicates & merge J->I
    keyword = keyword.lower().replace("j", "i")
    key_letters = []
    for ch in keyword:
        if ch.isalpha() and ch not in key_letters:
            key_letters.append(ch)

    # Add remaining letters A–Z (except J)
    for ch in "abcdefghijklmnopqrstuvwxyz":
        if ch == "j":
            continue
        if ch not in key_letters:
            key_letters.append(ch)

    # Create 5x5 matrix
    matrix = [key_letters[i:i + 5] for i in range(0, 25, 5)]
    return matrix


def prepare_text(text):
    text = text.lower().replace("j", "i")
    text = "".join(ch for ch in text if ch.isalpha())

    prepared = ""
    i = 0
    while i < len(text):
        a = text[i]
        b = ""
        if i + 1 < len(text):
            b = text[i + 1]
        if a == b:
            prepared += a + "x"
            i += 1
        else:
            if b:
                prepared += a + b
                i += 2
            else:
                prepared += a + "x"
                i += 1
    return prepared


def find_position(matrix, ch):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == ch:
                return i, j
    return None


def encrypt_pair(a, b, matrix):
    ra, ca = find_position(matrix, a)
    rb, cb = find_position(matrix, b)

    if ra == rb:  # Same row
        return matrix[ra][(ca + 1) % 5], matrix[rb][(cb + 1) % 5]
    elif ca == cb:  # Same column
        return matrix[(ra + 1) % 5][ca], matrix[(rb + 1) % 5][cb]
    else:  # Rectangle
        return matrix[ra][cb], matrix[rb][ca]


def decrypt_pair(a, b, matrix):
    ra, ca = find_position(matrix, a)
    rb, cb = find_position(matrix, b)

    if ra == rb:  # Same row
        return matrix[ra][(ca - 1) % 5], matrix[rb][(cb - 1) % 5]
    elif ca == cb:  # Same column
        return matrix[(ra - 1) % 5][ca], matrix[(rb - 1) % 5][cb]
    else:  # Rectangle
        return matrix[ra][cb], matrix[rb][ca]


def playfair_encrypt(plaintext, keyword):
    matrix = generate_key_matrix(keyword)
    text = prepare_text(plaintext)
    ciphertext = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]
        x, y = encrypt_pair(a, b, matrix)
        ciphertext += x + y

    return ciphertext.upper(), matrix


def playfair_decrypt(ciphertext, keyword):
    matrix = generate_key_matrix(keyword)
    text = ciphertext.lower().replace("j", "i")
    plaintext = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]
        x, y = decrypt_pair(a, b, matrix)
        plaintext += x + y

    return plaintext


# ========== MAIN PROGRAM ==========
if __name__ == "__main__":
    keyword = input("Enter keyword: ")
    plaintext = input("Enter message: ")

    cipher, matrix = playfair_encrypt(plaintext, keyword)
    print("\n5x5 Key Matrix:")
    for row in matrix:
        print(" ".join(row))

    print("\nEncrypted Message:", cipher)

    decrypted = playfair_decrypt(cipher, keyword)
    print("Decrypted Message:", decrypted)
