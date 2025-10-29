def check_anagrams():
    str1 = input("Введите первую строку").replace(" "," ").lower()
    str2 = input("Ведите вторую строку").replace(" "," ").lower()

    if sorted(str1) == sorted(str2):
       print("Строки являются анаграммами")
    else:
       print("Строки неявляются анаграммами")
    check_anagrams()