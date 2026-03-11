import numpy as np

# 1. Створіть двовимірний масив 3x3 з випадкових цілих чисел від 1 до 100.
matrix = np.random.randint(1, 101, size=(3, 3))

print("Початковий масив:")
print(matrix)

# 2. Обчисліть суму всіх елементів масиву.
total_sum = np.sum(matrix)
print("\nСума всіх елементів:", total_sum)

# 3. Знайдіть максимальне та мінімальне значення в масиві, а також їхні індекси.
min_value = np.min(matrix)
max_value = np.max(matrix)

min_index = np.unravel_index(np.argmin(matrix), matrix.shape)
max_index = np.unravel_index(np.argmax(matrix), matrix.shape)

print("\nМінімальне значення:", min_value, "Індекс:", min_index)
print("Максимальне значення:", max_value, "Індекс:", max_index)

# 4. Відсортуйте масив по кожному рядку.
sorted_matrix = np.sort(matrix, axis=1)

print("\nМасив після сортування рядків:")
print(sorted_matrix)