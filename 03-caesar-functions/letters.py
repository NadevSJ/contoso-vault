# Local Program

# Count uppercase and lowercase ASCII letters in a message
def count_letters(message: str) -> int:
    letter_count: int = 0               # initialize the counting variable to zero
    for character in message:
        # Check if the character is a letter
        if character.isalpha():
            letter_count += 1          # increment the counting variable if the character is a letter

    #Not considering/ignoring the characters not are the letters while not incrementing the counter variable
    return letter_count

# Main Program 

message: str = input("Message: ")

total_no_of_letters: int = count_letters(message)

print("Letters:", total_no_of_letters)