import string

paragraph = input("Enter a paragraph: ")

words = paragraph.split()

longest_words = ""
max_length = 0

for word in words:
    cleaned_word = word.strip(string.punctuation)

    if len(cleaned_word) > max_length:
       longest_words = cleaned_word
       max_length = len(cleaned_word)

print(f"the biggest word is '{longest_words}' with {max_length} alphabets.")
