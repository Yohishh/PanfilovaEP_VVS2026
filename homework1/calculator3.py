def calculator(a, b, c):
    if (c == '+'):
      return(a + b)
    elif (c == '-'):
       return(a - b)
    elif (c == '*'):
        return(a * b)
    elif (c == '/'):
        if (b == 0):
          return("Обидно")
        else:
          return(a / b)
    else:
       return("Очень обидно")


while True:
    a = int(input('Умоляю введите пожалуйста число: '))
    b = int(input('Ведите пожалуйста другое число: '))
    c = input('Введите желаемую операцию: ')
    print(calculator(a, b,c))