def count_letters(text):

    vowels = 0
    consonants = 0

    for char in text:
        if char.lower() in "aeiou":
            vowels = vowels + 1

        elif char.isalpha():
            consonants = consonants + 1

    return vowels, consonants


text = input("Enter a string: ")

v, c = count_letters(text)

print("Total Vowels:", v)
print("Total Consonants:", c)