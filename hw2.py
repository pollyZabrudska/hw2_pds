import numpy as np

# Створення масиву з 200 випадкових чисел
array = np.random.randint(-100, 101, 200)

print("Початковий масив:")
print(array)

# Маска для додатніх чисел
positive_mask = array > 0
positive_numbers = array[positive_mask]

print("\nДодатні числа:")
print(positive_numbers)

# Замінюємо від’ємні значення на 0
array[array < 0] = 0

print("\nМасив після заміни від’ємних на 0:")
print(array)

# Середнє значення
mean_value = np.mean(array)

print("\nСереднє значення:", mean_value)