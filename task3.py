def is_palindrome(word):
    word = word.lower()  # приведення до одного регістру
    left = 0
    right = len(word) - 1

    while left < right:
        if word[left] != word[right]:
            return False
        left += 1
        right -= 1

    return True

# Введення даних
user_word = input("Введіть слово: ")

if is_palindrome(user_word):
    print("Введене слово є паліндромом.")
else:
    print("Введене слово не є паліндромом.")
