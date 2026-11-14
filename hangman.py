word = input("Player 1, enter the secret word: ").lower()

hidden_word = []
for letter in word:
    hidden_word.append("_")

guesses_left = len(word)

print("Word to guess:", hidden_word)
print("You have", guesses_left, "chances.")

while guesses_left > 0:
    guess = input("Guess a letter: ").lower()
    
    if guess in word:
        print("Good! That letter is there.")
        for i in range(len(word)):
            if word[i] == guess:
                hidden_word[i] = guess
    else:
        guesses_left = guesses_left - 1
        print("Wrong! You have", guesses_left, "chances left.")
        
        if guesses_left == 0:
            break
        
    print("Current word:", hidden_word)
    
    if "_" not in hidden_word:
        print("\nYou win! The word was:", word)
        break