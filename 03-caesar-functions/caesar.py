ALPHABET_SIZE: int = 26

# Shift a single character within its own case and wrap around A-Z or a-z and leave non-letter characters as it is
def shift_char(character: str, key: int) -> str:
    # Handle uppercase letters
    if "A" <= character <= "Z":
        shifted_upper: int = ord(character) + key
        if shifted_upper > ord("Z"):
            shifted_upper = shifted_upper - ALPHABET_SIZE  # shifted_upper value when passed Z's ASCII value -> wrap to start while deduct ALPHABET_SIZE from shifted_upper
        if shifted_upper < ord("A"):
            shifted_upper = shifted_upper + ALPHABET_SIZE  # shifted_upper value when lower than A's ASCII value -> add ALPHABET_SIZE to shifted_upper
        result_upper: str = chr(shifted_upper)
        return result_upper

    # Handle lowercase letters
    if "a" <= character <= "z":
        shifted_lower: int = ord(character) + key
        if shifted_lower > ord("z"):
            shifted_lower = shifted_lower - ALPHABET_SIZE  # shifted_lower value when passed z's ASCII value -> wrap to start while deduct ALPHABET_SIZE from shifted_lower
        if shifted_lower < ord("a"):
            shifted_lower = shifted_lower + ALPHABET_SIZE  # shifted_lower value when lower than a's ASCII value -> add ALPHABET_SIZE to shifted_lower
        result_lower: str = chr(shifted_lower)
        return result_lower

    # Leave non-letter characters unchanged
    return character


# Define a function to encrypt a full message by shifting each character
def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)
    return ciphertext


# Define a function to decrypt ciphertext by encrypting with the opposite key ( negation of the key value )
def decrypt(ciphertext: str, key: int) -> str:
    plaintext: str = encrypt(ciphertext, -key)
    return plaintext

message: str = input("Message: ")
key: int = int(input("Key: "))

encrypted_message: str = encrypt(message, key)
decrypted_message: str = decrypt(encrypted_message, key)

print("Ciphertext:", encrypted_message)
print("Plaintext:", decrypted_message)

assert decrypted_message == message