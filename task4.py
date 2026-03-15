def quick_sort(arr):
    # Базова умова рекурсії
    if len(arr) <= 1:
        return arr
   
    # Вибір опорного елемента
    pivot = arr[len(arr) // 2]
   
    # Розподіл елементів
    left = []
    middle = []
    right = []
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x > pivot:
            right.append(x)
        else:
            middle.append(x)


    # Рекурсивний виклик
    return quick_sort(left) + middle + quick_sort(right)


# Вхідні дані
numbers = [2, 100, 8, 0, -1, 5.2]
print("Початковий масив:", numbers)
sorted_numbers = quick_sort(numbers)
print("Відсортований масив:", sorted_numbers)