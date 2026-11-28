item_code: str = "TEA-250G"
letters: int = 0
for character in item_code:
    if "A" < character < "Z":
        letters += 1
print("Letters:", letters)

# After fixing the bug ( line no.04) - The correct code snipet

item_code: str = "TEA-250G"
letters: int = 0
for character in item_code:
    if "A" <= character <= "Z":
        letters += 1
print("Letters:", letters)