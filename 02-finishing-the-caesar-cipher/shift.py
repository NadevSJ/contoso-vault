ALPHABET_SIZE = 26

message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext = ""

for character in message: 
    if "A" <= character <= "Z":
        shifted = ord(character) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)
    else:
        ciphertext += character        


print(ciphertext)         