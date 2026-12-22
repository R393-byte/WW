text = input("Введіть рядок: ")
result = ""

for char in text:
    if not char.isdigit():
        result += char

print("Рядок без цифр:", result)
#2
#name = input("Введіть прізвище: ").lower()

#max_count = 0
#best_letter = ""

#for letter in name:
#    if name.count(letter) > max_count:
#        max_count = name.count(letter)
#        best_letter = letter

#print("Найчастіша літера:", best_letter)
#print("Кількість:", max_count)