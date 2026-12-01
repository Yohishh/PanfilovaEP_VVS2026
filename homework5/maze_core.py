import random


def GenerateLevel(width, height):
    # Сначала заполняем карту случайными типами клеток.
    labyrinth = []
    for row in range(height):
        cells = []
        for column in range(width):
            cell = random.choice([".", ".", ".", "C", "M", "T", "#", "R"])
            cells.append(cell)
        labyrinth.append(cells)

    # Ключ находится в случайной внутренней клетке.
    keyx = random.randint(1, width - 2)
    keyy = random.randint(1, height - 2)

    # Прокладываем безопасный путь от старта к ключу, затем к порталу.
    # На каждом шаге случайно выбираем одно из подходящих направлений.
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

    # На первом шаге гарантированно есть сундук.
    chestx = path[1][0]
    chesty = path[1][1]
    labyrinth[chesty][chestx] = "C"
    # Одна комната копирования гарантированно есть на безопасном пути.
    copyx = path[-2][0]
    copyy = path[-2][1]
    labyrinth[copyy][copyx] = "R"
    labyrinth[keyy][keyx] = "K"
    labyrinth[height - 1][width - 1] = "P"
    return labyrinth


# Общие параметры и подписи для двух интерфейсов.
DIFFICULTY = {
    "Лёгкая": (25, 5, 10),
    "Обычная": (40, 10, 20),
    "Сложная": (55, 20, 30),
}

COPYABLE = ["зелье", "палка", "камень"]
DIRECTIONS = [("↑", 0, -1, 0, 1), ("←", -1, 0, 1, 0),
              ("↓", 0, 1, 1, 1), ("→", 1, 0, 1, 2)]
CELLS = {
    "?": ("#243843", "#b8cdd3"),
    ".": ("#e5efe8", "#526961"),
    "#": ("#616b76", "#ffffff"),
    "@": ("#117562", "#ffffff"),
    "C": ("#f9deb0", "#624111"),
    "K": ("#ffe873", "#544304"),
    "R": ("#dcd3f6", "#493579"),
    "M": ("#f6c2bc", "#682421"),
    "T": ("#fbd0a9", "#703b14"),
    "P": ("#bde4f2", "#174a65"),
}
LEGEND = "@ — игрок    ? — скрыто    # — стена    . — проход\nC — сундук    K — ключ    P — портал\nM — монстр    T — ловушка    R — копирование"
RULES = (
    "Найди ключ и доберись до портала. Стрелки перемещают игрока. "
    "Клетки открываются при посещении, а стены — при столкновении.\n\n"
    "Зелье даёт до 30 HP. Меч из палки и камня снижает урон монстров. "
    "В комнате R выбери зелье, палку или камень из инвентаря и нажми "
    "«Скопировать». Каждый заряд работает один раз.\n\n"
    "Сложность меняет урон монстров и ловушек. "
    "На каждой карте есть безопасный путь к ключу и порталу."
)


def ReadSize(text, name):
    try:
        size = int(text)
    except ValueError:
        raise ValueError(f"{name}: введи целое число от 3 до 20.") from None
    if size < 3 or size > 20:
        raise ValueError(f"{name}: допустимы числа от 3 до 20.")
    return size


class MazeGame:
    # Здесь хранятся данные одной партии. Методы возвращают сообщение для окна.
    def __init__(self, width, height, difficulty):
        self.width = width
        self.height = height
        self.difficulty = difficulty
        self.board = GenerateLevel(width, height)
        self.opened = [[False for column in range(width)] for row in range(height)]
        self.opened[0][0] = True
        self.x = 0
        self.y = 0
        self.hp = 100
        self.items = []
        self.result = ""
        self.damage, self.sword_damage, self.trap_damage = DIFFICULTY[difficulty]

    def symbol(self, x, y):
        if x == self.x and y == self.y:
            return "@"
        if self.opened[y][x]:
            return self.board[y][x]
        return "?"

    def move(self, dx, dy):
        x = self.x + dx
        y = self.y + dy
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return "Дальше край карты."
        self.opened[y][x] = True
        cell = self.board[y][x]
        if cell == "#":
            return "Здесь стена. Игрок остался на месте."

        self.x = x
        self.y = y
        if cell in ["C", "K", "M", "T"]:
            self.board[y][x] = "."

        if cell == "C":
            self.items.extend(["палка", "камень", "зелье"])
            return "В сундуке найдены палка, камень и зелье."
        elif cell == "K":
            self.items.append("ключ")
            return "Ключ найден. Теперь можно открыть портал."
        elif cell == "M":
            damage = self.sword_damage if "меч" in self.items else self.damage
            return self.hurt(damage, "Монстр")
        elif cell == "T":
            return self.hurt(self.trap_damage, "Ловушка")
        elif cell == "R":
            return "Комната копирования. Выбери предмет из инвентаря."
        elif cell == "P":
            if "ключ" in self.items:
                self.items.remove("ключ")
                self.result = "Победа!"
                return "Ключ открыл портал. Ты выбралась из лабиринта."
            return "Портал закрыт. Сначала найди ключ."
        return "Пустая клетка."

    def hurt(self, damage, source):
        self.hp = max(0, self.hp - damage)
        if self.hp == 0:
            self.result = "Проигрыш"
        return f"{source}: потеряно {damage} HP."

    def heal(self):
        if "зелье" not in self.items:
            return "В инвентаре нет зелья."
        if self.hp == 100:
            return "Здоровье уже полное."
        self.items.remove("зелье")
        restored = min(30, 100 - self.hp)
        self.hp += restored
        return f"Зелье восстановило {restored} HP."

    def craft(self):
        if "меч" in self.items:
            return "У тебя уже есть меч."
        if "палка" not in self.items or "камень" not in self.items:
            return "Для меча нужны палка и камень."
        self.items.remove("палка")
        self.items.remove("камень")
        self.items.append("меч")
        return "Меч готов. Монстры будут наносить меньше урона."

    def copy_preview(self, item):
        if self.board[self.y][self.x] != "R":
            raise ValueError("Для копирования нужна комната R с зарядом.")
        if not item:
            raise ValueError("Выбери предмет в инвентаре.")
        if item not in COPYABLE or item not in self.items:
            raise ValueError("Можно копировать только имеющееся зелье, палку или камень.")
        preview = self.items.copy()
        preview.append(item)
        return preview

    def copy_item(self, item):
        self.copy_preview(item)
        self.items.append(item)
        self.board[self.y][self.x] = "."
        return f"Скопирован предмет «{item}». Заряд комнаты потрачен."

    def inventory_action(self, action, index):
        if action == "Сортировать":
            self.items.sort()
            return "Инвентарь отсортирован."
        elif action == "Развернуть":
            self.items.reverse()
            return "Порядок предметов развёрнут."
        elif action == "Первые два":
            return "Первые два предмета: " + (", ".join(self.items[:2]) or "пусто")
        elif action == "Без камней":
            filtered = [item for item in self.items if item != "камень"]
            return "Список без камней: " + (", ".join(filtered) or "пусто")
        elif action == "Выбросить последний":
            if not self.items:
                return "Инвентарь пуст."
            if self.items[-1] == "ключ":
                return "Ключ нужен для выхода."
            return f"Выброшен предмет «{self.items.pop()}»."

        if index < 0 or index >= len(self.items):
            return "Выбери предмет в инвентаре."
        item = self.items[index]
        if action == "Найти":
            return f"Первый «{item}» в списке под номером {self.items.index(item) + 1}."
        if item == "ключ":
            return "Ключ нужен для выхода."
        self.items.remove(item)
        return f"Выброшен один предмет «{item}»."


ITEM_ACTIONS = [
    "Сортировать", "Развернуть", "Найти", "Выбросить",
    "Выбросить последний", "Первые два", "Без камней",
]
