# Програма знаходить найдовшу послідовність нулів у рядку

binary_string = input("Введіть рядок нулів та одиниць: ")

count = 0          # поточна кількість нулів
max_count = 0      # найбільша кількість нулів підряд

for char in binary_string:
    if char == '0':
        count += 1
        if count > max_count:
            max_count = count
    else:
        count = 0  # якщо зустріли '1', обнуляємо лічильник

print(max_count)
