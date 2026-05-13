import random
words = ["python", "java", "apple", "tiger", "robot"]

word = random.choice(words)
word_letters = list(word)

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

display = ["_"] * len(word)

print("Welcome to Hangman Game!")

while incorrect_guesses < max_attempts and "_" in display:
    print("\nWord:", " ".join(display))
    print("Guessed letters:", guessed_letters)
    print(f"Remaining attempts: {max_attempts - incorrect_guesses}")

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print(" Enter a single valid letter!")
        continue

    if guess in guessed_letters:
        print(" You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        print("Wrong guess!")
        incorrect_guesses += 1

if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)