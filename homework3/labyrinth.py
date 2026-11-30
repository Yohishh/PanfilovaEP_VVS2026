import random


def Size(name):
    while True:
        text = input(name)
        try:
            size = int(text)
        except ValueError:
            print("Нужно ввести целое число. Например: 7")
            continue
        if size >= 3 and size <= 20:
            return size
        else:
            print("Введите число от 3 до 20, чтобы карту было удобно читать.")


def Map(labyrinth, opened, x, y):
    print("\nВаш лабиринт:")
    for row in range(len(labyrinth)):
        for column in range(len(labyrinth[row])):
            if column == x and row == y:
                print("@", end=" ")
            elif opened[row][column]:
                print(labyrinth[row][column], end=" ")
            else:
                print("?", end=" ")
        print()
    print("@ — вы, ? — скрыто, . — пусто, # — стена")
    print("C — сундук, M — монстр, T — ловушка, K — ключ, P — портал")
    print("R — комната копирования предметов")


def Inventory(items):
    while True:
        print("\nВаш инвентарь: ", items)
        print("Вам доступны следующие методы и действия:")
        print("remove — выбросить один предмет по названию.")
        print("pop — выбросить последний предмет из списка.")
        print("sort — расположить предметы по алфавиту.")
        print("reverse — развернуть текущий порядок предметов.")
        print("index — проверить наличие предмета и узнать его номер.")
        print("slice — показать первые два предмета с помощью среза.")
        print("filter — показать список без камней с помощью генератора списка.")
        print("craft — создать меч из палки и камня. Меч снижает урон монстров.")
        print("back — вернуться в лабиринт.")
        operation = input("Введите желаемое действие: ").strip().lower()

        if operation == "remove":
            item = input("Какой предмет будем выбрасывать?: ").strip().lower()
            if item in items:
                items.remove(item)
                print("Вы выбросили: ", item)
            else:
                print("Такого предмета у вас нет.")
        elif operation == "pop":
            if len(items) > 0:
                print("Вы выбросили: ", items.pop())
            else:
                print("Инвентарь пуст, выбрасывать нечего.")
        elif operation == "sort":
            items.sort()
            print("Ваш результат: ", items)
        elif operation == "reverse":
            items.reverse()
            print("Ваш результат: ", items)
        elif operation == "index":
            item = input("Какой предмет будем искать?: ").strip().lower()
            if item in items:
                print("Индекс предмета (счёт с нуля): ", items.index(item))
                print("Номер предмета (счёт с единицы): ", items.index(item) + 1)
            else:
                print("Такого предмета у вас нет.")
        elif operation == "slice":
            print("Срез items[:2] берёт первые два элемента: ", items[:2])
        elif operation == "filter":
            result = [item for item in items if item != "камень"]
            print("Новый список без камней: ", result)
            print("Настоящий инвентарь: ", items)
        elif operation == "craft":
            if "палка" in items and "камень" in items:
                items.remove("палка")
                items.remove("камень")
                items.append("меч")
                print("Вы создали меч! Палка и камень потрачены.")
            else:
                print("Для создания меча нужны палка и камень.")
        elif operation == "back":
            break
        else:
            print("Такого действия нет. Введите одно из действий из меню.")


def CopyItem(items):
    print("Здесь можно скопировать одно зелье, палку или камень из инвентаря.")
    print("Ваш инвентарь: ", items)
    item = input("Что копируем? Введите название или back для отмены: ").strip().lower()
    if item == "back":
        return False
    if item not in ["зелье", "палка", "камень"]:
        print("Этот предмет нельзя скопировать.")
        return False
    if item not in items:
        print("Такого предмета у вас нет.")
        return False

    copyitems = items.copy()
    copyitems.append(item)
    print("После копирования у вас будет: ", copyitems)
    answer = input("Потратить заряд комнаты? y/n: ").strip().lower()
    if answer == "y":
        items.append(item)
        print("Вы получили ещё один предмет: ", item)
        return True
    return False


def GenerateLevel(width, height):
    labyrinth = []
    for row in range(height):
        cells = []
        for column in range(width):
            cell = random.choice([".", ".", ".", "C", "M", "T", "#", "R"])
            cells.append(cell)
        labyrinth.append(cells)

    keyx = random.randint(1, width - 2)
    keyy = random.randint(1, height - 2)

    x = 0
    y = 0
    path = [[x, y]]
    labyrinth[y][x] = "."
    targets = [[keyx, keyy], [width - 1, height - 1]]
    for target in targets:
        while x != target[0] or y != target[1]:
            directions = []
            if x < target[0]:
                directions.append("right")
            if y < target[1]:
                directions.append("down")
            direction = random.choice(directions)
            if direction == "right":
                x += 1
            else:
                y += 1
            labyrinth[y][x] = "."
            path.append([x, y])

    chestx = path[1][0]
    chesty = path[1][1]
    labyrinth[chesty][chestx] = "C"
    copyx = path[-2][0]
    copyy = path[-2][1]
    labyrinth[copyy][copyx] = "R"
    labyrinth[keyy][keyx] = "K"
    labyrinth[height - 1][width - 1] = "P"
    return labyrinth


def Game():
    print("Вы попали в лабиринт. Найдите ключ, а затем портал, чтобы выбраться.")
    print("В начале у вас 100 HP. При 0 HP игра заканчивается проигрышем.")
    print("Задайте размеры карты от 3 до 20 клеток по каждой стороне.")
    width = Size("Введите ширину лабиринта: ")
    height = Size("Введите высоту лабиринта: ")

    labyrinth = GenerateLevel(width, height)

    opened = []
    for row in range(height):
        visible = []
        for column in range(width):
            visible.append(False)
        opened.append(visible)

    x = 0
    y = 0
    hp = 100
    items = []
    opened[y][x] = True

    while hp > 0:
        Map(labyrinth, opened, x, y)
        print("Ваше здоровье: ", hp)
        print("Ваши координаты (x, y), счёт с нуля: ", x, y)
        print("\nВам доступны следующие действия:")
        print("w — шаг вверх; s — шаг вниз; a — шаг влево; d — шаг вправо.")
        print("i — открыть инвентарь: предметы, методы списков и создание меча.")
        if labyrinth[y][x] == "R":
            print("copy — сделать копию одного зелья, палки или камня. Комната одноразовая.")
        if "зелье" in items and hp < 100:
            print("heal — выпить одно зелье и восстановить до 30 HP, максимум 100.")
        print("q — закончить игру.")
        print("Вводите команды в английской раскладке и нажимайте Enter.")
        operation = input("Введите желаемое действие: ").strip().lower()

        if operation == "q":
            print("Вы закончили игру.")
            return
        elif operation == "i":
            Inventory(items)
            continue
        elif operation == "copy":
            if labyrinth[y][x] == "R":
                if CopyItem(items):
                    labyrinth[y][x] = "."
            else:
                print("Копировать предметы можно только в комнате R с зарядом.")
            continue
        elif operation == "heal":
            if "зелье" not in items:
                print("У вас нет зелья.")
            elif hp == 100:
                print("У вас уже полное здоровье. Зелье не потрачено.")
            else:
                items.remove("зелье")
                hp = min(100, hp + 30)
                print("Вы выпили зелье. Ваше здоровье: ", hp)
            continue

        newx = x
        newy = y
        if operation == "w":
            newy -= 1
        elif operation == "s":
            newy += 1
        elif operation == "a":
            newx -= 1
        elif operation == "d":
            newx += 1
        else:
            print("Такого действия нет. Выберите действие из меню.")
            continue

        if newx < 0 or newx >= width or newy < 0 or newy >= height:
            print("Вы не можете выйти за границу лабиринта.")
            continue
        elif labyrinth[newy][newx] == "#":
            opened[newy][newx] = True
            print("Вы наткнулись на стену. Игрок остался на месте.")
            continue

        x = newx
        y = newy
        opened[y][x] = True
        cell = labyrinth[y][x]
        if cell == ".":
            print("Вы попали на пустую клетку. Ничего не произошло.")
        elif cell == "C":
            loot = ["палка", "камень", "зелье"]
            items.extend(loot)
            print("Вы нашли сундук! Метод extend добавил предметы: ", loot)
            labyrinth[y][x] = "."
        elif cell == "M":
            if "меч" in items:
                hp -= 10
                print("Вы сразились с монстром с помощью меча. Потеряно 10 HP.")
            else:
                hp -= 40
                print("Вы сразились с монстром без меча. Потеряно 40 HP.")
            labyrinth[y][x] = "."
        elif cell == "T":
            hp -= 20
            print("Вы попали в ловушку. Потеряно 20 HP.")
            labyrinth[y][x] = "."
        elif cell == "R":
            print("Вы нашли комнату копирования! Введите copy, чтобы воспользоваться ей.")
        elif cell == "K":
            items.append("ключ")
            print("Вы нашли ключ! Метод append добавил его в инвентарь.")
            labyrinth[y][x] = "."
        elif cell == "P":
            if "ключ" in items:
                items.remove("ключ")
                Map(labyrinth, opened, x, y)
                print("Ключ открыл портал. Вы выбрались из лабиринта. Победа!")
                return
            else:
                print("Вы нашли портал, но он закрыт. Сначала найдите ключ.")

    print("Ваше здоровье закончилось. Вы проиграли.")


Game()
