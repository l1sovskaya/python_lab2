# практична робота 2. завдання 1. варіант 20

sentence = input("Введіть речення (щонайменше 7 слів): ")
words = sentence.split()

# перевірка, що введено щонайменше 7 слів
while len(words) < 7:
    print(f"Помилка! Ви ввели лише {len(words)} сл., а потрібно щонайменше 7.")
    sentence = input("Введіть речення ще раз: ")
    words = sentence.split()

print("\nКількість літер у кожному слові:")
for word in words:
    # очищаємо слово від розділових знаків (коми, крапки тощо), щоб рахувались лише літери
    clean_word = "".join(ch for ch in word if ch.isalpha())
    print(f"'{clean_word}' — {len(clean_word)} літер(и)")
