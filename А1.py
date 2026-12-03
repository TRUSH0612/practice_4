import random 
import time
while True:
    try:
        N = int(input("Введите количество примеров: "))
        if N <= 0:
            print("Отказано")
        else:
            break
    except: #если ввели строку 
        print("Введите число!!")
all_time = 0 #все время
r_ans = 0 #трушные ответы
q = 1 #вопрос
for i in range(N):
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    start_time = time.time()
    x = 0
    print(F'вопрос {q}\\{N}')
    q += 1
    while True:
        try:
            ans = int(input(F"{a} × {b} = "))
            break
        except:
            print("Введите число")
    spend_time = time.time() - start_time
    spend_time = round(spend_time, 2)
    all_time += spend_time
    sol = a * b #какой должен быть ответ
    if sol == ans:
        print(F'Верно!!! (время:{spend_time})')
        r_ans += 1
    else:
        print(F'Ни верно( правильно:{sol} (время:{spend_time})')
avg_time = all_time / N #сред время
avg_time = round(avg_time, 2) #округление 
per = (r_ans / N) * 100 #процент трушных примеров
per = round(per, 2) #округление 
print('===========================================')
print('СТАТИСТИКА:')
print('===========================================')
print("общее время:", all_time)
print('среднее время на вопрос:', avg_time)
print(F'правильных ответов: {r_ans}\\{N}')
print('процент правильных: ', per, '%', sep="")
