def reverse_string(text):
    reversed_text = ""

    for i in range(len(text) - 1, -1, -1):
        reversed_text += text[i]

    return reversed_text

# Введення даних
user_input = input("Введіть рядок: ")

result = reverse_string(user_input)

print(f"Обернений рядок: {result}")
