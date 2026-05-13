from House import House
import random

class Village:
    def __init__(self, pole, canvas):
        self.pole = pole
        self.canvas = canvas
        self.houses = []
        self.villagers = 0

    def count_villagers(self):
        villagers = 0
        for house in self.houses:
            villagers += house.villagers
        self.villagers = villagers

    def add_house(self):
        if not self.houses:
            x, y = self.pole.castle_locations[0], self.pole.castle_locations[1]
            available = self.pole.check_cage(x, y)
            if available:
                x, y = random.choice(available)
                self.pole.array2d[x][y] = 1
                self.houses.append(House(x, y))
                self.pole.draw_house(self.canvas, x, y)
        elif self.houses[-1].villagers < 5:
            x, y = self.houses[-1].x, self.houses[-1].y
            available = self.pole.check_cage(x, y)
            if available:
                x, y = random.choice(available)
                self.pole.array2d[x][y] = 1
                self.houses.append(House(x, y))
                self.pole.draw_house(self.canvas, x, y)
        else:
            self.come_villagers()
            self.count_villagers()

    def come_villagers(self):
        for house in self.houses:
            house.come_villagers()