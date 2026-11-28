DAYS_IN_WEEK = 7

day: int = int(input("Day: "))

days_to_wait: int = int(input("Days to wait: "))

#Arithmetic operation - adding - add day and days to wait to get delivery date result

delivery_day = day + days_to_wait   

# Make the if condition - first I will right the algorithm for the if condition

# delivery_day > DAYS_IN_WEEK -> Then -> delivery_day = delivery_day - DAYS_IN_WEEK  --simplify--> delivery_day -= DAYS_IN_WEEK

#Write the code

if delivery_day > DAYS_IN_WEEK:
    delivery_day -= DAYS_IN_WEEK

# Print Statement

print("Delivery day: "+ str(delivery_day))