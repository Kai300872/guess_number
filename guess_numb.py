import random 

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