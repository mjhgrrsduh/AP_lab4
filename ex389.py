number = input("Введіть число: ")
rev_number = number[::-1]
parts = [rev_number[i:i+3] for i in range(0, len(rev_number), 3)]
formatted_number = ','.join(parts)[::-1]
print(formatted_number)