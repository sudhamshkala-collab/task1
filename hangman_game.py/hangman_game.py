import random

# List of predefined words
words = ["python", "apple", "table", "house", "robot"]

# Randomly select a word
word = random.choice(words)

# Create hidden word using underscores
guessed_word = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Number of attempts
attempts = 6

print("=" * 40)
print("      WELCOME TO HANGMAN GAME")
print("=" * 40)

while attempts > 0 and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Guessed Letters:", ", ".join(guessed_letters))
    print("Remaining Attempts:", attempts)

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("Correct Guess!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

    else:
        print("Wrong Guess!")
        attempts -= 1

# Game Result
if "_" not in guessed_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The word was:", word)