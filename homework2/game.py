def Lvl1():
    print("Вы попали на 1-й уровень. Вам доступны методы upper, lower, capitalize")
    texttest = "пРиВет МИР"
    print("Тестовый текст: ", texttest)
    print("Метод upper делает все буквы заглавными. Пример: ", texttest.upper())
    print("Метод lower делает все буквы строчными. Пример: ", texttest.lower())
    print("Метод capitilize делает первую букву предложения заглавной, а остальные строчными. Пример: ", texttest.capitalize())
    
    while True:
        text = input("Введите свой текст: ")
        operation = input("Введите желаемый метод: ")
        if operation == "upper":
            print("Ваш результат: ", text.upper())
        elif operation == "lower":
            print("Ваш результат: ", text.lower())
        else:
            print("Ваш результат: ", text.capitalize())

def Lvl2():
    print("Вы попали на 2-й уровень. Вам доступны методы find, replace, count")
    texttest = "Ботать это круто. Очень круто"
    print("Тестовый текст: ", texttest)
    print("Метод find ищет первое вхождение слова в введенный текст. Пример, найдём слово круто: ", texttest.find("круто"))
    print("Метод replace заменяет определенный набор символов на другой определенное количество раз(или все). Пример, заменим все круто на приятно: ", texttest.replace("круто", "приятно"))
    print("Метод count считает сколько раз определенная буква появилась в тексте (и с какого символа считаем). Пример, посчитаем сколько всего букв о: ", texttest.count("о"))
        
    while True:
        text = input("Введите свой текст: ")
        operation = input("Введите желаемый метод: ")
        if operation == "find":
            findt = input("Что будем искать?: ")
            print("Ваш результат: ", text.find(findt))
        elif operation == "replace":
            inpt = input("Что будем заменять?: ")
            replt = input("А на что?: ")
            flag = input("Один раз? Y/N: ")
            if flag == "Y":
                print("Ваш результат: ", text.replace(inpt, replt))
            else:
                counter = int(input("Сколько?:"))
                print("Ваш результат: ", text.replace(inpt, replt, counter))
        else:
            countt = input("Какую букву будем искать?: ")
            flag = input("Во всём тексте? Y/N: ")
            if flag == "Y":
                print("Ваш результат: ", text.count(countt))
            else:
                counter = int(input("С какого символа?:"))
                print("Ваш результат: ", text.count(countt, counter))

def Lvl3():
    print("Вы попали на 3-й уровень. Вам доступны методы split и join")
    texttest = "1, 2, 3"
    print("Тестовый текст: ", texttest)
    testlist = texttest.split(", ")
    print("Метод split разделяет строку на список по указанному разделителю. Пример, разобьем тестовую строку по запятой: ", testlist)
    print("Метод join соединяет список в единую строку вместе с указанным разделителем. Пример, соединим предыдущий полученный список пробелами: ", " ".join(testlist))

    while True:
        operation = input("Введите желаемую операцию: ")
        if operation == "split":
            text = input("Введите свой текст: ")
            iter = input("Введите свой желаемый разделитель: ")
            result = text.split(iter)
            print("Ваш результат: ", result)
            flag = input("Может быть соединим её как-нибудь обратно с помощью join? Y/N: ")
            if flag == "Y":
                iter = input("С помощью какого символа будем соединять текст в строку?: ")
                print("Ваш результат: ", iter.join(result))
            else:
                print("Ну ладно(")
        else:
            flag = input("Может быть сначала split? Y/N: ")
            if flag == "Y":
                text = input("Введите свой текст: ")
                iter = input("Введите свой желаемый разделитель: ")
                print("Ваш результат: ", text.split(iter))
            else:
                text = input("Ладно, тогда введите свой список в одну строку, разделяя элементы с помощью ; :")
                textlist = text.split("; ")
                iter = input("С помощью какого символа будем соединять текст в строку?: ")
                print("Ваш результат: ", iter.join(textlist))
    
def Lvl4():
    print("Вы попали на 4-й уровень. Вам доступны методы isdigit, isalpha, strip")
    texttesta = "1234*&%^$"
    texttestb = "    abc1234    "
    print("Тестовые тексты:", texttesta, texttestb)
    print("Метод isdigit проверяет, состоит ли строка только из цифр. Пример: texttest_a -", texttesta.isdigit(), "texttest_b -", texttestb.isdigit())
    print("Метод isalpha проверяет, состоит ли строка только из буквенных символов. Пример: texttest_a -", texttesta.isalpha(), "texttest_b -", texttestb.isalpha())
    print("Метод strip возвращает копию строки, в которой удалены начальные и конечные символы (по умолчанию пробелы и спецсимволы). Пример: texttest_a -", texttesta.strip(), "texttest_b -", texttestb.strip())
    
    while True:
        text = input("Введите свой текст: ")
        operation = input("Введите желаемый метод: ")
        if operation == "isdigit":
            print("Ваш результат: ", text.isdigit())
        elif operation == "isalpha":
            print("Ваш результат: ", text.isalpha())
        else:
            flag = input("Удаление по умолчанию? Y/N: ")
            if (flag == "Y"):
                print("Ваш результат: ", text.strip())
            else:
                chars = input("Введите нежелательные символы: ")
                print("Ваш результат: ", text.strip(chars))
                
def Lvl5():
    print("Вы попали на 5-й уровень. Вам доступна возможность сделать свою строку красивой")
    texttest = "      pYthOn;is;AWESome"
    print("Тестовый текст: ", texttest)
    texttest = texttest.strip().replace(";", " ").capitalize()
    print("Пример: ", texttest)
    
    while True:
        text = input("Введите свой текст: ")
        text = text.strip().replace(";", " ").capitalize()
        print("Ваш результат: ", text)
    


lvl = int(input("Введите уровень: "))
if (lvl == 1):
    Lvl1()
elif (lvl == 2):
    Lvl2()
elif (lvl == 3):
    Lvl3()
elif (lvl == 4):
    Lvl4()
else:
    Lvl5()
