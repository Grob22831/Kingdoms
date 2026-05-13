import random
class Pole:
    def __init__(self, canvas):

        self.array2d = [[0 for _ in range(200)] for _ in range(200)]
        self.castle_locations = self.initiate_kingdom(canvas)


    # 2 - kingdom
    # 1 - house
    # допустим рандомом выбрали точку запомнили её
    # расчитаем точки вокруг например

    def check_cage(self, x,y):
        cage = [
            [x-1,y-1],
            [x-1, y],
            [x, y-1],
            [x+1, y],
            [x, y+1],
            [x+1, y+1]
        ]
        dots = []
        for c in cage:
            if (c[0]>=0 and c[1]>=0) and (c[0]<200 and c[1]<200):
                if self.array2d[c[0]][c[1]] == 0:
                    dots.append(c)
        return  dots
    def draw_house(self, canvas, x, y):
        x1 = x*5
        x2 = x1+5
        y1 = y*5
        y2 = y1+5
        square = canvas.create_rectangle(x1, y1, x2, y2, fill='blue')

    def initiate_kingdom(self, canvas):
        kingdom = [random.randint(1, 199), random.randint(1, 199)]
        x1 = kingdom[0]*5
        x2 = x1+5
        y1 = kingdom[1]*5
        y2 = y1+5
        square = canvas.create_rectangle(x1, y1, x2, y2, fill='red')
        self.array2d[kingdom[0]][kingdom[1]] = 2
        return kingdom