
import random

# Список доступних варіантів
options = ["rock", "paper", "scissors"]

# Введення імені користувача
name = input("Enter your name: ")
print(f"Hello, {name}")

# Початковий рейтинг користувача
rating = 0

# Читання рейтингу з файлу
try:
    with open("rating.txt", "r", encoding="utf-8") as file:
        for line in file:
            player, score = line.split()
            if player == name:
                rating = int(score)
                break
except FileNotFoundError:
    pass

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

        # Перевірка результату гри
        if user_choice == computer_choice:
            print(f"There is a draw ({computer_choice})")
            rating += 50

        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print(f"Well done. The computer chose {computer_choice} and failed")
            rating += 100

        else:
            print(f"Sorry, but the computer chose {computer_choice}")
