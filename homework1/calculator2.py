def sum(a, b):
    return a + b
def sub(a, b):
    return a - b
def mul(a, b):
    return(a * b)
def div(a, b):
    if (b == 0):
        return "NO"
    else:
        return a / b


a = input('Умоляю введите пожалуйста число: ')
a = int(a)
b = input('Ведите пожалуйста другое число: ')
b = int(b)
c = input('Введите желаемую операцию: ')
if (c == '+'):
    print(sum(a, b))
elif (c == '-'):
    print(sub(a, b))
elif (c == '*'):
    print(mul(a, b))
elif (c == '/'):
    print(div(a, b))
else:
    print("Очень обидно")
