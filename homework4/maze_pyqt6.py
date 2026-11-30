import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QBrush, QColor, QFont, QPen
from PyQt6.QtWidgets import (
    QApplication, QComboBox, QGraphicsScene, QGraphicsView, QGridLayout,
    QGroupBox, QHBoxLayout, QLabel, QLineEdit, QListWidget, QMainWindow,
    QMessageBox, QProgressBar, QPushButton, QVBoxLayout, QWidget,
)

from maze_core import CELLS, DIFFICULTY, DIRECTIONS, ITEM_ACTIONS, LEGEND, RULES, MazeGame, ReadSize


class MapView(QGraphicsView):
    def __init__(self):
        super().__init__()
        self.game = None
        self.setScene(QGraphicsScene(self))
        self.setBackgroundBrush(QBrush(QColor("#14252e")))
        self.setMinimumSize(380, 340)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.draw(self.game)

    def draw(self, game):
        self.game = game
        scene = self.scene()
        scene.clear()
        width = self.viewport().width()
        height = self.viewport().height()
        scene.setSceneRect(0, 0, width, height)

        if game is None:
            text = scene.addSimpleText("Здесь появится карта")
            text.setBrush(QBrush(QColor("#d3e5e8")))
            text.setPos((width - text.boundingRect().width()) / 2,
                        (height - text.boundingRect().height()) / 2)
            return

        size = max(1, min(width // game.width, height // game.height))
        left = (width - size * game.width) // 2
        top = (height - size * game.height) // 2
        font = QFont("monospace")
        font.setPixelSize(min(22, max(10, size - 4)))
        font.setBold(True)
        for y in range(game.height):
            for x in range(game.width):
                symbol = game.symbol(x, y)
                background, foreground = CELLS[symbol]
                px = left + x * size
                py = top + y * size
                scene.addRect(px, py, size, size, QPen(QColor("#14252e")), QBrush(QColor(background)))
                text = scene.addSimpleText(symbol, font)
                text.setBrush(QBrush(QColor(foreground)))
                text.setPos(px + (size - text.boundingRect().width()) / 2,
                            py + (size - text.boundingRect().height()) / 2)


class MazeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.game = None
        self.setWindowTitle("Лабиринт · PyQt6")
        self.resize(700, 540)

        # Вертикальная компоновка окна и горизонтальная для карты с панелью.
        central = QWidget()
        self.setCentralWidget(central)
        main = QVBoxLayout(central)
        title = QLabel("Лабиринт")
        title.setFont(QFont("", 19, QFont.Weight.Bold.value))
        main.addWidget(title)

        settings = QGroupBox("Настройки карты")
        main.addWidget(settings)
        settings_row = QHBoxLayout(settings)
        self.width_input = QLineEdit("8")
        self.height_input = QLineEdit("8")
        for label, field in [("Ширина", self.width_input), ("Высота", self.height_input)]:
            field.setMaximumWidth(48)
            settings_row.addWidget(QLabel(label))
            settings_row.addWidget(field)
        self.difficulty = QComboBox()
        self.difficulty.addItems(list(DIFFICULTY))
        self.difficulty.setCurrentText("Обычная")
        settings_row.addWidget(self.difficulty)
        settings_row.addStretch()
        start_button = QPushButton("Новая игра")
        start_button.clicked.connect(self.start)
        settings_row.addWidget(start_button)
        help_button = QPushButton("Правила")
        help_button.clicked.connect(self.help)
        settings_row.addWidget(help_button)

        playing = QHBoxLayout()
        main.addLayout(playing, 1)
        left = QVBoxLayout()
        playing.addLayout(left, 1)
        self.map = MapView()
        left.addWidget(self.map, 1)
        left.addWidget(QLabel(LEGEND))

        side = QVBoxLayout()
        playing.addLayout(side)
        self.health = QLabel("Здоровье")
        side.addWidget(self.health)
        self.health_bar = QProgressBar()
        self.health_bar.setRange(0, 100)
        self.health_bar.setValue(0)
        self.health_bar.setTextVisible(False)
        side.addWidget(self.health_bar)

        movement = QGroupBox("Ход")
        side.addWidget(movement)
        arrows = QGridLayout(movement)
        self.move_buttons = []
        for label, dx, dy, row, column in DIRECTIONS:
            button = QPushButton(label)
            button.clicked.connect(lambda checked=False, dx=dx, dy=dy: self.move(dx, dy))
            arrows.addWidget(button, row, column)
            self.move_buttons.append(button)

        side.addWidget(QLabel("Инвентарь"))
        self.items = QListWidget()
        self.items.setMinimumWidth(178)
        self.items.setMaximumHeight(100)
        side.addWidget(self.items)
        self.action = QComboBox()
        self.action.addItems(ITEM_ACTIONS)
        side.addWidget(self.action)
        self.apply_button = QPushButton("Применить")
        self.apply_button.clicked.connect(self.inventory_action)
        side.addWidget(self.apply_button)
        row = QHBoxLayout()
        side.addLayout(row)
        self.heal_button = QPushButton("Лечиться")
        self.heal_button.clicked.connect(self.heal)
        row.addWidget(self.heal_button)
        self.craft_button = QPushButton("Сделать меч")
        self.craft_button.clicked.connect(self.craft)
        row.addWidget(self.craft_button)
        self.copy_button = QPushButton("Скопировать в комнате R")
        self.copy_button.clicked.connect(self.copy_item)
        side.addWidget(self.copy_button)
        side.addStretch()

        self.status = QLabel()
        self.status.setWordWrap(True)
        main.addWidget(self.status)
        self.refresh("Укажи размеры от 3 до 20 и нажми «Новая игра».")

    def help(self):
        QMessageBox.information(self, "Правила", RULES)

    def start(self):
        try:
            width = ReadSize(self.width_input.text(), "Ширина")
            height = ReadSize(self.height_input.text(), "Высота")
        except ValueError as error:
            QMessageBox.warning(self, "Проверь размеры", str(error))
            return
        self.game = MazeGame(width, height, self.difficulty.currentText())
        self.refresh("Карта готова. Найди ключ, а затем портал.")

    def refresh(self, message):
        self.map.draw(self.game)
        previous = self.items.currentRow()
        self.items.clear()
        active = self.game is not None and not self.game.result
        if self.game is not None:
            self.health.setText(f"Здоровье: {self.game.hp}/100")
            self.health_bar.setValue(self.game.hp)
            self.items.addItems(self.game.items)
            if 0 <= previous < len(self.game.items):
                self.items.setCurrentRow(previous)
        for button in self.move_buttons + [self.heal_button, self.craft_button, self.apply_button]:
            button.setEnabled(active)
        room = active and self.game.board[self.game.y][self.game.x] == "R"
        self.copy_button.setEnabled(room)
        self.status.setText(message)

    def move(self, dx, dy):
        message = self.game.move(dx, dy)
        self.refresh(message)
        if self.game.result:
            QMessageBox.information(self, self.game.result, message)

    def heal(self):
        self.refresh(self.game.heal())

    def craft(self):
        self.refresh(self.game.craft())

    def inventory_action(self):
        self.refresh(self.game.inventory_action(self.action.currentText(), self.items.currentRow()))

    def copy_item(self):
        index = self.items.currentRow()
        item = self.game.items[index] if index >= 0 else ""
        try:
            preview = self.game.copy_preview(item)
        except ValueError as error:
            QMessageBox.warning(self, "Копирование", str(error))
            return
        answer = QMessageBox.question(self, "Копирование",
                                      "Будет в инвентаре: " + ", ".join(preview)
                                      + "\n\nПотратить заряд комнаты?",
                                      QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                                      QMessageBox.StandardButton.No)
        if answer == QMessageBox.StandardButton.Yes:
            self.refresh(self.game.copy_item(item))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MazeWindow()
    window.show()
    sys.exit(app.exec())
