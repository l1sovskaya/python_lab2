# практична робота 2. завдання 2. варіант 20

def split_digits_and_letters(items):
    """Розбиття списку на два списки: окремо цифри та окремо літери."""
    digits = []
    letters = []
    for item in items:
        if item.isdigit():
            digits.append(item)
        elif item.isalpha():
            letters.append(item)
    return digits, letters

# основна частина програми
user_input = input("Введіть елементи списку (цифри та літери) через пробіл: ")
original_list = user_input.split()

print("\nПочатковий список:", original_list)

digits_list, letters_list = split_digits_and_letters(original_list)

print("Список цифр:", digits_list)
print("Список літер:", letters_list)
