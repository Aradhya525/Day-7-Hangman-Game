import random

stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', r'''
    +---+
    |   |
    O   |
    |   |
   / \  |
        |
        |
=========''', r'''
    +---+
    |   |
    O   |
    |   |
        |
        |
=========''', r'''
    +---+
    |   |
    O   |
        |
        |
        |
=========''', r'''
    +---+
    |   |
        |
        |
        |
        |
=========''']


# Predefined word lists
fruits = ["apple", "banana", "mango", "orange", "grape"]
vegetables = ["carrot", "potato", "onion", "tomato", "cabbage"]
animals = ["tiger", "elephant", "lion", "giraffe", "zebra"]
countries = ["india", "france", "brazil", "japan", "canada"]
sports = ["cricket", "football", "tennis", "hockey", "basketball"]

# Put categories in a list
categories = [fruits, vegetables, animals, countries, sports]

# Choose a category and a random word
print("\t\t\tWELCOME TO HANGMAN")
print('''Chose any category:
      1. Fruits
      2. Vegetables
      3. Animals
      4. Countries
      5. Sports''')

chosen_category = int(input("Pick any one category: "))
word = random.choice(categories[chosen_category-1])

# Game 
guessed_letters = set()
attempts = len(stages)-1  # number of wrong guesses allowed

print(f"Category: {chosen_category}")
print("_ " * len(word))  # initial blanks

# Game loop
while attempts > 0:
    guess = input("Guess a letter: ").lower()
    while len(guess)!=1 or not(guess.isalpha()):
        guess = input("Enter a valid letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.add(guess)

    if guess in word:
        print("Correct!")
    else:
        attempts -= 1
        print(f" Wrong! Attempts left: {attempts}")
        print(stages[attempts])

    # Display current progress
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print(display_word)

    # Check win condition
    if "_" not in display_word:
        print("Congratulations! You guessed the word:", word)
        break

# If attempts run out
if attempts == 0:
    print("Game Over! The word was:", word)