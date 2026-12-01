import sqlite3
import tkinter as tk
from tkinter import font, messagebox, ttk

from maze_core import CELLS, DIFFICULTY, DIRECTIONS, ITEM_ACTIONS, LEGEND, RULES, MazeGame, ReadSize
from maze_db import HISTORY_COLUMNS, ReadHistory, ReadPlayerName, SaveResult


class MazeWindow:
    def __init__(self, root):
        self.root = root
        self.game = None
        root.title("Лабиринт · Tkinter")
        root.minsize(660, 510)

        frame = ttk.Frame(root, padding=12)
        frame.pack(fill="both", expand=True)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(2, weight=1)
        ttk.Label(frame, text="Лабиринт", font=("TkDefaultFont", 19, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w"
        )

        settings = ttk.LabelFrame(frame, text="Настройки карты", padding=8)
        settings.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(6, 10))
        ttk.Label(settings, text="Ширина").grid(row=0, column=0)
        self.width = ttk.Entry(settings, width=5)
        self.width.insert(0, "8")
        self.width.grid(row=0, column=1, padx=(4, 10))
        ttk.Label(settings, text="Высота").grid(row=0, column=2)
        self.height = ttk.Entry(settings, width=5)
        self.height.insert(0, "8")
        self.height.grid(row=0, column=3, padx=(4, 10))
        self.difficulty = ttk.Combobox(settings, values=list(DIFFICULTY), width=10, state="readonly")
        self.difficulty.set("Обычная")
        self.difficulty.grid(row=0, column=4, padx=(0, 10))
        ttk.Button(settings, text="Новая игра", command=self.start).grid(row=0, column=5, padx=(0, 5))
        ttk.Button(settings, text="Правила", command=self.help).grid(row=0, column=6)
        ttk.Label(settings, text="Игрок").grid(row=1, column=0, sticky="w", pady=(6, 0))
        self.name_input = ttk.Entry(settings, width=22)
        self.name_input.grid(row=1, column=1, columnspan=4, sticky="w", padx=4, pady=(6, 0))
        ttk.Button(settings, text="История партий", command=self.history).grid(
            row=1, column=5, columnspan=2, sticky="e", pady=(6, 0)
        )

        self.canvas = tk.Canvas(frame, width=400, height=340, background="#14252e",
                                highlightthickness=0)
        self.canvas.grid(row=2, column=0, sticky="nsew", padx=(0, 12))
        self.canvas.bind("<Configure>", self.draw)
        self.map_font = font.Font(root=root, family="monospace", size=12, weight="bold")
        ttk.Label(frame, text=LEGEND, justify="left").grid(row=3, column=0, sticky="w", pady=(6, 0))

        side = ttk.Frame(frame)
        side.grid(row=2, column=1, rowspan=2, sticky="ns")
        side.columnconfigure(0, weight=1)
        self.health = ttk.Label(side, text="Здоровье")
        self.health.grid(row=0, column=0, sticky="w")
        self.health_bar = ttk.Progressbar(side, maximum=100)
        self.health_bar.grid(row=1, column=0, sticky="ew", pady=(3, 6))

        arrows = ttk.LabelFrame(side, text="Ход", padding=4)
        arrows.grid(row=2, column=0, sticky="ew")
        self.move_buttons = []
        for label, dx, dy, row, column in DIRECTIONS:
            button = ttk.Button(arrows, text=label, width=4,
                                command=lambda dx=dx, dy=dy: self.move(dx, dy))
            button.grid(row=row, column=column, padx=2, pady=2)
            arrows.columnconfigure(column, weight=1)
            self.move_buttons.append(button)

        ttk.Label(side, text="Инвентарь").grid(row=3, column=0, sticky="w", pady=(8, 2))
        inventory_frame = ttk.Frame(side)
        inventory_frame.grid(row=4, column=0, sticky="ew")
        inventory_frame.columnconfigure(0, weight=1)
        self.items = tk.Listbox(inventory_frame, height=4, width=20, exportselection=False)
        scroll = ttk.Scrollbar(inventory_frame, orient="vertical", command=self.items.yview)
        self.items.configure(yscrollcommand=scroll.set)
        self.items.grid(row=0, column=0, sticky="ew")
        scroll.grid(row=0, column=1, sticky="ns")

        self.action = ttk.Combobox(side, values=ITEM_ACTIONS, state="readonly", width=19)
        self.action.current(0)
        self.action.grid(row=5, column=0, sticky="ew", pady=(5, 2))
        self.apply_button = ttk.Button(side, text="Применить", command=self.inventory_action)
        self.apply_button.grid(row=6, column=0, sticky="ew")
        actions = ttk.Frame(side)
        actions.grid(row=7, column=0, sticky="ew", pady=4)
        actions.columnconfigure((0, 1), weight=1)
        self.heal_button = ttk.Button(actions, text="Лечиться", command=self.heal)
        self.heal_button.grid(row=0, column=0, sticky="ew", padx=(0, 2))
        self.craft_button = ttk.Button(actions, text="Сделать меч", command=self.craft)
        self.craft_button.grid(row=0, column=1, sticky="ew")
        self.copy_button = ttk.Button(side, text="Скопировать в комнате R", command=self.copy_item)
        self.copy_button.grid(row=8, column=0, sticky="ew")

        self.status = ttk.Label(frame, text="", wraplength=620, justify="left")
        self.status.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        self.refresh("Введи имя и размеры от 3 до 20, затем нажми «Новая игра».")

    def help(self):
        messagebox.showinfo("Правила", RULES, parent=self.root)

    def start(self):
        try:
            player_name = ReadPlayerName(self.name_input.get())
            width = ReadSize(self.width.get(), "Ширина")
            height = ReadSize(self.height.get(), "Высота")
        except ValueError as error:
            messagebox.showerror("Проверь данные", str(error), parent=self.root)
            return
        self.game = MazeGame(width, height, self.difficulty.get())
        self.player_name = player_name
        self.refresh(f"Игрок: {self.player_name}. Найди ключ, а затем портал.")

    def history(self):
        try:
            rows = ReadHistory()
        except sqlite3.Error as error:
            messagebox.showerror("База данных", f"Не удалось прочитать историю.\n{error}",
                                 parent=self.root)
            return

        dialog = tk.Toplevel(self.root)
        dialog.title("История партий")
        dialog.transient(self.root)
        panel = ttk.Frame(dialog, padding=12)
        panel.pack(fill="both", expand=True)
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(1, weight=1)
        caption = "Последние 100 завершённых партий" if rows else "Завершённых партий пока нет."
        ttk.Label(panel, text=caption).grid(row=0, column=0, sticky="w", pady=(0, 6))
        table = ttk.Treeview(panel, columns=HISTORY_COLUMNS, show="headings", height=10)
        table.grid(row=1, column=0, sticky="nsew")
        for heading, width in zip(HISTORY_COLUMNS, (145, 75, 100, 95, 55, 165)):
            table.heading(heading, text=heading)
            table.column(heading, width=width, minwidth=width, anchor="center")
        for row in rows:
            table.insert("", "end", values=row)
        scroll = ttk.Scrollbar(panel, orient="vertical", command=table.yview)
        scroll.grid(row=1, column=1, sticky="ns")
        table.configure(yscrollcommand=scroll.set)

    def draw(self, event=None):
        self.canvas.delete("all")
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        if self.game is None:
            self.canvas.create_text(width / 2, height / 2, text="Здесь появится карта",
                                    fill="#d3e5e8", font=self.map_font)
            return
        size = max(1, min(width // self.game.width, height // self.game.height))
        left = (width - size * self.game.width) // 2
        top = (height - size * self.game.height) // 2
        self.map_font.configure(size=-min(22, max(10, size - 4)))
        for y in range(self.game.height):
            for x in range(self.game.width):
                symbol = self.game.symbol(x, y)
                background, foreground = CELLS[symbol]
                px = left + x * size
                py = top + y * size
                self.canvas.create_rectangle(px, py, px + size, py + size,
                                             fill=background, outline="#14252e")
                self.canvas.create_text(px + size / 2, py + size / 2, text=symbol,
                                        fill=foreground, font=self.map_font)

    def refresh(self, message):
        self.draw()
        previous = self.selected_index()
        self.items.delete(0, "end")
        active = self.game is not None and not self.game.result
        if self.game is not None:
            self.health.configure(text=f"Здоровье: {self.game.hp}/100")
            self.health_bar["value"] = self.game.hp
            for item in self.game.items:
                self.items.insert("end", item)
            if 0 <= previous < len(self.game.items):
                self.items.selection_set(previous)
        for button in self.move_buttons + [self.heal_button, self.craft_button, self.apply_button]:
            button.configure(state="normal" if active else "disabled")
        room = active and self.game.board[self.game.y][self.game.x] == "R"
        self.copy_button.configure(state="normal" if room else "disabled")
        self.status.configure(text=message)

    def selected_index(self):
        selection = self.items.curselection()
        return selection[0] if selection else -1

    def move(self, dx, dy):
        if self.game.result:
            return
        message = self.game.move(dx, dy)
        self.refresh(message)
        if self.game.result:
            try:
                SaveResult(self.player_name, self.game)
            except sqlite3.Error as error:
                message += f"\n\nРезультат не сохранён.\n{error}"
            else:
                message += "\n\nРезультат сохранён в истории партий."
            messagebox.showinfo(self.game.result, message, parent=self.root)

    def heal(self):
        self.refresh(self.game.heal())

    def craft(self):
        self.refresh(self.game.craft())

    def inventory_action(self):
        self.refresh(self.game.inventory_action(self.action.get(), self.selected_index()))

    def copy_item(self):
        index = self.selected_index()
        item = self.game.items[index] if index >= 0 else ""
        try:
            preview = self.game.copy_preview(item)
        except ValueError as error:
            messagebox.showwarning("Копирование", str(error), parent=self.root)
            return
        if messagebox.askyesno("Копирование", "Будет в инвентаре: " + ", ".join(preview)
                               + "\n\nПотратить заряд комнаты?", parent=self.root):
            self.refresh(self.game.copy_item(item))


if __name__ == "__main__":
    root = tk.Tk()
    window = MazeWindow(root)
    root.mainloop()
