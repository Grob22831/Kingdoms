from Village import Village

class Kingdom:
    def __init__(self, village):
        self.villagers = 0
        self.villages = [village]

    def add_village(self):
        if len(self.villages[-1].houses) >= 5:
            self.villages.append(Village(self.villages[-1].pole, self.villages[-1].canvas))
        else:
            for village in self.villages:
                village.add_house()

    def count_villagers(self):
        villagers = 0
        for village in self.villages:
            villagers += village.villagers
        self.villagers = villagers