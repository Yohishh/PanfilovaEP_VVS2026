class EngiCalc:
    def __init__(self):
        pass

    def sum(a, b):
        print(a + b)
    def sub(a, b):
        print(a - b)
    def mul(a, b):
        print(a * b)
    def div(a, b):
        if (b == 0):
            print("NO")
        else:
            print(a / b)


a = input('Умоляю введите пожалуйста число: ')
a = int(a)
b = input('Ведите пожалуйста другое число: ')
b = int(b)
calc = EngiCalc

c = input('Введите желаемую операцию: ')
if (c == '+'):
    EngiCalc.sum(a, b)
elif (c == '-'):
    EngiCalc.sub(a, b)
elif (c == '*'):
    EngiCalc.mul(a, b)
elif (c == '/'):
    EngiCalc.div(a, b)
else:
    print("Очень обидно")
    