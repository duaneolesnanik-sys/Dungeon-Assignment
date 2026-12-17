class Space:
    def __init__(self):
        self.is_wall = False
        self.objects = []

    def get_symbol(self):
        return "#" if self.is_wall else "."

class Dungeon:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[Space() for x in range(width)] for y in range(height)]

    def is_valid_position(self, x, y) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def get_space(self, x, y) -> Space:
        return self.grid[y][x] if self.is_valid_position(x,y) else None

    def set_wall(self, x, y) -> bool:
        if self.is_valid_position(x,y):
            self.get_space(x, y).is_wall = True
        return self.is_valid_position(x,y)

    def display(self):
        for y in range(self.height):
            for x in range(self.width):
                print(self.get_space(x, y).get_symbol(), end = " ")
            print("")

def main():
    dungeon = Dungeon(10, 10)
    for x in range(10):
        for y in (range(10) if x%9 == 0 else [0,9]):
            dungeon.set_wall(x,y)
    dungeon.set_wall(5,4)
    dungeon.set_wall(2,2)
    dungeon.set_wall(7,6)
    dungeon.set_wall(6,7)
    dungeon.set_wall(3,6)
    dungeon.set_wall(5,2)
    # print(dungeon.get_space(0,0))
    # print(dungeon.get_space(-1,0))
    # print(dungeon.get_space(10,0))
    # print(dungeon.set_wall(0,10))
    # dun2 = Dungeon(4,3)
    # dun2.set_wall(2,2)
    # dun2.display()
    dungeon.display()

if __name__ == "__main__":
    main()