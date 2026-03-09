import time
questions = {'Сколько планет в солнечной системе?': '8', 'Столица России?': 'Москва'}
score = 0
for q, a in questions.items():
    start = time.time()
    user_answer = input(q + " ")
    end_time = time.time()
    print(f'Время ответа {round(end_time - start, 1)} сек')
    if user_answer.lower() == a.lower():
        print('Правильно')
        score = score + 1
    else:
        print("Неправильно")
print(f'Ваш результат {score} из {len(questions)}')
print()

