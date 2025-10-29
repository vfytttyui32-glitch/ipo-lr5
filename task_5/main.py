a = input("Введите слово = ")
vowels ="уеыаоэяиюё"
vowel_count = sum(1 for char in a if char in vowels)
print(f"Гласные: {vowel_count}")