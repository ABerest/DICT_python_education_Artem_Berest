import random

# Список доступних варіантів
options = ["rock", "paper", "scissors"]

# Основний цикл гри
while True:
    user_choice = input()

    # Перевірка команди завершення
    if user_choice == "!exit":
        print("Bye!")
        break

    # Перевірка правильності введення
    elif user_choice not in options:
        print("Invalid input")

    else:
        # Випадковий вибір комп'ютера
        computer_choice = random.choice(options)

        # Перевірка результату гри
        if user_choice == computer_choice:
            print(f"There is a draw ({computer_choice})")

        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print(f"Well done. The computer chose {computer_choice} and failed")

        else:
            print(f"Sorry, but the computer chose {computer_choice}")
