import string
while True: 
    x = 0
    packets = input("Введите последовательных пакетов данных: ")
    if not all(char in '01' for char in packets):
        print('Только нолики и единицы')
        x = 1
    if len(packets) < 5:
        print('Попробуйте ввести больше 5')
        x = 1
    if x == 0:
        break
count = len(packets) 
count_0 = packets.count('0') 
prev_packet = None 
seq_0 = 0 
for packet in packets:
    if prev_packet == None:
        prev_packet = packet
    if packet == "0":
        if seq_0 == 0:
            seq_0 = 1
        if prev_packet == packet:
            seq_0 += 1
    prev_packet = packet
persent = (count_0 / count) * 100
persent = round(persent, 2) #округляет до двух знаков посде точки
print('Общее количество пакетов:', count)
print('Количество потерянных пакетов:', count_0)
print('Длина самой длиной последовательности потерянных пакетов:', seq_0)
print('Процент патерь: ', persent, '%', sep="")
if persent <= 1:
    print('Качество связи: отличное качество')
elif persent <= 5:
    print('Качество связи: хорошее качество')
elif persent <= 10:
    print('Качество связи: удовлетворительное качество')
elif persent <= 20:
    print('Качество связи: плохое качество')
else:
    print('Качество связи: критическое состояние сети')
