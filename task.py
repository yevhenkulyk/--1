def find_minimum(a, b, c):
    minimum = a
    if b < minimum:
        minimum = b
    if c < minimum:
        minimum = c
    return minimum

# Введення даних
num1 = float(input("Введіть перше число: "))
num2 = float(input("Введіть друге число: "))
num3 = float(input("Введіть третє число: "))

result = find_minimum(num1, num2, num3)
print(f"Найменше значення: {result}")
