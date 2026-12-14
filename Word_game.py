import random
import string
from nltk.corpus import words

valid_words = set(words.words())


def generate_random_letters(count=6):
    return random.choices(string.ascii_lowercase, k=count)


def is_valid_word(word, letters):
    return(
        word in valid_words
        and all(word.count(l) <= letters.count(l) for l in set(word))
    )
def generate_valid_words(letters):
    possible_words = []

    for word in valid_words:
        if len(word) >= 2 and all(
            word.count(l) <= letters.count(l) for l in set(word)
        ):
            possible_words.append(word)
            
    return sorted(possible_words)
def play_game():
 letters = generate_random_letters()
 print(f"\nUse these letters to form words: {' '.join(letters)}")
 correct_count = 0
 required_count = 3

 print(f"\nFind {required_count} valid words using the given letters.\n")

 found_words = []

 for attempt in range(required_count):
   
    user_word = input(f"Enter word {attempt + 1}: ").strip().lower()

    if is_valid_word(user_word, letters) and user_word not in found_word:

        print("Correct!")
        correct_count += 1
        found_words.append(user_word)
    else:
       print("Incorrect or invalid word. Try again.")

 if correct_count < required_count:

     missing_words = [
         word for word in generate_valid_words(letters)
         if word not in found_words
    ]

     print("\n Here are some valid words you could have found:")

     for word in missing_words[:20]:
        print(f" - {word}")

 if correct_count == required_count:
     print("\nCongratulations! You found all the 3 words.")
 else:
     print("\n Game over! Better luck next time.")

 play_game()