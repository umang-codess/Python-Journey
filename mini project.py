"""MINI PROJECT
###guess the no.
import random

# Random target number between 1 and 100
target = random.randint(1, 100)

while True:
    userchoice = int(input("Guess the target (1-100): "))

    if userchoice == target:
        print("Success: Correct guess!")
        break  # exit the loop if correct
    elif userchoice < target:
        print("Your number is too small. Guess a larger number.")
    else:
        print("Your number is too big. Guess a smaller number.")"""
        
        
###random password generator
import random
import string

pass_len = 12

# All possible characters
char_values = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = ""
for i in range(pass_len):
    password += random.choice(char_values)

print("Your random password:", password)