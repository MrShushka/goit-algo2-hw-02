def find_min_max(arr):
    # Базовий випадок — якщо масив містить лише один елемент
    if len(arr) == 1:
        return arr[0], arr[0]
    
    # Якщо масив містить два елементи — просто порівнюємо їх
    if len(arr) == 2:
        if arr[0] < arr[1]:
            return arr[0], arr[1]
        else:
            return arr[1], arr[0]
    
    # Розділяємо масив навпіл
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])
    
    # Об’єднуємо результати підмасивів
    overall_min = left_min if left_min < right_min else right_min
    overall_max = left_max if left_max > right_max else right_max
    
    return overall_min, overall_max

numbers = [3, 7, 2, 9, 4, 1, 8]
result = find_min_max(numbers)
print("Мінімум:", result[0])
print("Максимум:", result[1])