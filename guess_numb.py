import random 
while True:
    secret = random.randint(1, 100)
    attempts = 0
    print("Привет! Я загадал число от 1 до 100. Угадай его!")
    while True:
        try:
            guess = int(input("Твоя догадка: "))
            attempts += 1
            if guess == secret:
                print(f"Угадал! Попыток: {attempts}")
                break
            elif guess < secret:
                print("Больше!")
            else:
                print("Меньше!")
        except ValueError:
            print("Введи число!")
        
    print("\n"+ "-"*20 + "\n")
    a = input("Хочешь сыграть еще раз? (да(yes)/нет(no)): ").strip().lower()

    if a == 'нет' or a == 'no' or a == 'n':
        print("Спасибо за игру! Перезапусти программу, чтобы сыграть снова.")
    else:
        print("Отлично! Начинаем новую игру...\n")
