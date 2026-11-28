# Read a message and a key
# Decrypt it again to prove the round trip
# Keep the case of each letter
# Leaves every character that is not a letter unchanged

ALPHABET_SIZE: int = 26

message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = ""

# To encrypt the received message from user
for character in message:
    # For Upper-Cases
    if "A" <= character <= "Z":
        shifted: int = ord(character) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)

    # For Lower-Cases
    elif "a" <= character <= "z":
        shifted: int = ord(character) + key
        if shifted > ord("z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)

    # For rest of the characters
    else:
        ciphertext += character

# To decrypt the encrypted message created
plaintext: str = ""

for character in ciphertext:
    # For Upper-Cases
    if "A" <= character <= "Z":
        unshifted: int = ord(character) - key
        if unshifted < ord("A"):
            unshifted += ALPHABET_SIZE
        plaintext += chr(unshifted)

    # For Lower-Cases
    elif "a" <= character <= "z":
        unshifted: int = ord(character) - key
        if unshifted < ord("a"):
            unshifted += ALPHABET_SIZE
        plaintext += chr(unshifted)

    # For rest of the characters
    else:
        plaintext += character

# Proving the round trip with an assert
assert plaintext == message

print("Ciphertext: " + ciphertext)
print("Plaintext: " + plaintext)