# практична робота 2. завдання 3. варіант 20

def count_vowels(text):
    """Визначає кількість голосних літер {a, e, i, o, u, y} у тексті."""
    vowels = {'a', 'e', 'i', 'o', 'u', 'y'}
    found_vowels = []
    count = 0

    for ch in text.lower():
        if ch in vowels:
            count += 1
            found_vowels.append(ch)

    return count, set(found_vowels)

# основна частина програми
text = input("Введіть текст із цифр і літер латинського алфавіту: ")
print("\nВведений текст:", text)

total_count, unique_vowels = count_vowels(text)

print("Загальна кількість голосних літер у тексті:", total_count)
print("Унікальні голосні літери, знайдені в тексті:", unique_vowels)
