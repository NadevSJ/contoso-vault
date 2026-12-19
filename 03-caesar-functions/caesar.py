ALPHABET_SIZE: int = 26

# Shift a single character within its own case and wrap around A-Z or a-z and leave non-letter characters as it is
def shift_char(character: str, key: int) -> str:
    # Handle uppercase letters
    if character.isupper():
        position: int = ord(character) - ord("A")
        shifted_position: int = (position + key) % ALPHABET_SIZE
        shifted_character: str = chr(ord("A") + shifted_position)
        return shifted_character

    # Handle lowercase letters
    if character.isalpha():
        position: int = ord(character) - ord("a")
        shifted_position: int = (position + key) % ALPHABET_SIZE
        shifted_character: str = chr(ord("a") + shifted_position)
        return shifted_character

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