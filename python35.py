"""Count the vowels in a sentence."""

sentence = input("Enter a sentence: ")
vowel_count = sum(character.lower() in "aeiou" for character in sentence)

print(f"Number of vowels: {vowel_count}")
