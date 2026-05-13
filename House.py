import random
class House:
    def __init__(self, x, y):
        self.villagers = 0
        self.x  = x
        self.y = y
        self.size = 4
    def come_villagers(self):
        if self.villagers < 5:
            self.villagers += random.randint(1,3)