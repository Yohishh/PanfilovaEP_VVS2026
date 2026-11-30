a = input('Умоляю введите пожалуйста число: ')
a = int(a)
b = input('Ведите пожалуйста другое число: ')
b = int(b)
c = input('Введите желаемую операцию: ')
if (c == '+'):
    print(a + b)
elif (c == '-'):
    print(a - b)
elif (c == '*'):
    print(a * b)
elif (c == '/'):
    if (b == 0):
        print("Обидно")
    else:
        print(a / b)
else:
    print("Очень обидно")