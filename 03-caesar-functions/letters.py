# Local Program

# Count uppercase and lowercase ASCII letters in a message
def count_letters(message: str) -> int:
    letter_count: int = 0               # initialize the counting variable to zero
    for character in message:
        # Handle uppercase letters
        if ("A" <= character <= "Z"):
            letter_count += 1           # incerement the counting vaiable if the character is Upper case character

        # Handle lowercase letters
        elif ("a" <= character <= "z"):
            letter_count += 1           # incerement the counting vaiable if the character is Lower case character
    
    #Not considering/ignoring the characters not are the letters while not incrementing the counter variable
    return letter_count

# Main Program 

message: str = input("Message: ")

total_no_of_letters: int = count_letters(message)

print("Letters:", total_no_of_letters)