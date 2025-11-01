text = input("Введіть рядок: ")
symbol = input("Введіть символ: ")
first = text.find(symbol)
last = text.rfind(symbol)
if first != -1 and last != -1 and first != last:
    start = text[:first + 1]      
    middle = text[first + 1:last] 
    end = text[last:]             
    new_text = start + middle[::-1] + end
    print(new_text)
else:
    print("Символ має зустрічатися принаймні двічі!")
