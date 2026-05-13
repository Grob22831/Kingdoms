import tkinter as tk
from Cages import Pole
from Village import Village
from Kingdom import Kingdom
import time

# Создание окна
window = tk.Tk()
window.title("World")
window.geometry("1000x1000")

# Создаём холст (Canvas)
canvas = tk.Canvas(window, width=1000, height=1000, bg='green')
canvas.pack()

# Создаём объект Pole (передаём canvas)
pole = Pole(canvas)

# Создаём объект Village (передаём pole и canvas)
village = Village(pole, canvas)

# Создаём объект Kingdom и передаём в него village
kingdom = Kingdom(village)

# Цикл для создания деревень и отрисовки
def game_loop():
    kingdom.add_village()  # Вызываем создание деревни

    kingdom.count_villagers()  # Считаем жителей
    print(f"Количество жителей: {kingdom.villages}")
    window.after(1000, game_loop)  # Повторяем каждую секунду

# Запускаем цикл
game_loop()

# Запуск приложения
window.mainloop()