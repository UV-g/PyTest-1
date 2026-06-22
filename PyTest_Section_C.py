secret = 27
attempts = 0
max_attempts = 5
while attempts < max_attempts:
    guess = int(input("Guess the number (1 to 50): "))
    attempts = attempts + 1
    
    if guess == secret:
        print("Congratulations, You Guessed The Number Correctly!!")
        break
    
    difference = abs(secret - guess)
    
    if difference >= 20:
        print("Ice Cold!!")
    elif difference >= 10:
        print("Cold!")
    elif difference >= 5:
        print("Warm!")
    else:
        print("HOT!!")
        
    hearts_left = max_attempts - attempts
    print("Lives: ", hearts_left)
    
if guess != secret:
    print("Game Over!, The Secret Number was", secret)
