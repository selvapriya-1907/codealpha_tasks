import random

word_list = ['python', 'hangman', 'developer', 'computer', 'science', 'keyboard', 'programming']

word = random.choice(word_list)
word_letters = set(word)  
guessed_letters = set()
lives = 6

print(" Welcome to Hangman!")
print("_ " * len(word))

while lives > 0 and word_letters:
    print(f"\nLives left: {lives}")
    print("Guessed letters:", ' '.join(guessed_letters))

    display_word = [letter if letter in guessed_letters else '_' for letter in word]
    print("Word:", ' '.join(display_word))

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print(" Please enter a single alphabetic character.")
        continue

    if guess in guessed_letters:
        print(" You've already guessed that letter.")
        continue

    guessed_letters.add(guess)

    if guess in word_letters:
        word_letters.remove(guess)
        print(" Correct!")
    else:
        lives -= 1
        print(" Wrong!")


if not word_letters:
    print(f"\n Congratulations! You guessed the word: {word}")
else:
    print(f"\n Game Over! The word was: {word}")