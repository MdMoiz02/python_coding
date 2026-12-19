"""Check whether a word or phrase is a palindrome."""


def is_palindrome(text):
    normalized_text = "".join(character.lower() for character in text if character.isalnum())
    return normalized_text == normalized_text[::-1]


text = input("Enter a word or phrase: ")
if is_palindrome(text):
    print("The text is a palindrome.")
else:
    print("The text is not a palindrome.")
