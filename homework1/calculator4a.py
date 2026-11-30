class EngiCalc:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def sum():
        print(a + b)
    def sub():
        print(a - b)
    def mul():
        print(a * b)
    def div():
        if (b == 0):
            print("NO")
        else:
            print(a / b)


a = input('Умоляю введите пожалуйста число: ')
a = int(a)
b = input('Ведите пожалуйста другое число: ')
b = int(b)
calc = EngiCalc(a, b)

c = input('Введите желаемую операцию: ')
if (c == '+'):
    EngiCalc.sum()
elif (c == '-'):
    EngiCalc.sub()
elif (c == '*'):
    EngiCalc.mul()
elif (c == '/'):
    EngiCalc.div()
else:
    print("Очень обидно")
    