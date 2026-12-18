import random

# Введення імені користувача
name = input("Enter your name: ")
print(f"Hello, {name}")

# Початковий рейтинг користувача
rating = 0

# Читання рейтингу з файлу
try:
    with open("rating.txt", "r", encoding="utf-8") as file:
        for line in file:
            data = line.split()
            if len(data) == 2 and data[0] == name:
                rating = int(data[1])
                break
except FileNotFoundError:
    pass

# Введення доступних варіантів
user_options = input().strip()

# Вибір списку варіантів
if user_options == "":
    options = ["rock", "paper", "scissors"]
else:
    options = [option.strip() for option in user_options.split(",")]

print("Okay, let's start")

# Основний цикл гри
while True:
    user_choice = input()

    # Перевірка команди завершення
    if user_choice == "!exit":
        print("Bye!")
        break

    # Перевірка рейтингу
    elif user_choice == "!rating":
        print(f"Your rating: {rating}")

    # Перевірка правильності введення
    elif user_choice not in options:
        print("Invalid input")

    else:
        # Випадковий вибір комп'ютера
        computer_choice = random.choice(options)

        # Знаходження індексу вибору користувача
        user_index = options.index(user_choice)

        # Створення списку інших варіантів
        other_options = options[user_index + 1:] + options[:user_index]

        # Розділення списку навпіл
        half = len(options) // 2
        winning_options = other_options[:half]
        losing_options = other_options[half:]

        # Перевірка результату гри
        if user_choice == computer_choice:
            print(f"There is a draw ({computer_choice})")
            rating += 50

        elif computer_choice in winning_options:
            print(f"Sorry, but the computer chose {computer_choice}")

        else:
            print(f"Well done. The computer chose {computer_choice} and failed")
            rating += 100
