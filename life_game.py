from random import random
from time import sleep
import sys
import os

# Enable ANSI escape codes on Windows
if os.name == 'nt':
    os.system('')

class Symbol:
    def __init__(self):
        self.no_life = "⬛"
        self.life_sign = "⬜"
    
    def set_life_sign(self, sign: str):
        self.life_sign = sign

    def get_life_sign(self):
        return self.life_sign
    
    def get_no_life_sign(self):
        return self.no_life
    

class Drawer:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.symbol = Symbol()

    
    def begin_render(self):
        sys.stdout.write("\033[H")  # Move cursor to top-left
        self.lines = []
        self.line = ""

    def next_line(self):
        self.lines.append("".join(self.line) + "\n")
        self.line = ""

    def end_render(self):
        sys.stdout.write("".join(self.lines))
        sys.stdout.write("\033[J")  # Clear from cursor to end of screen
        sys.stdout.flush()
        
    def draw_cell(self, alive: bool):
        self.line += self.symbol.get_life_sign() if alive else self.symbol.get_no_life_sign()

class World:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.live_seed = 0.5
        self.state = self.init_dead_state()

    def init_dead_state(self):
        return [[0 for _ in range(self.width)] for _ in range(self.height)]

    def generate(self):
        for i in range(self.height):
            for j in range(self.width):
                self.state[i][j] = 1 if random() < self.live_seed else 0

    def step_forward(self):
        new_state = self.init_dead_state()
        for i in range(self.height):
            for j in range(self.width):
                live_neighbors = self.count_live_neighbors(i, j)
                if self.state[i][j] == 1:
                    new_state[i][j] = 1 if live_neighbors in (2, 3) else 0
                else:
                    new_state[i][j] = 1 if live_neighbors == 3 else 0
        self.state = new_state

    def count_live_neighbors(self, x: int, y: int):
        live_count = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                neighbor_x = x + i
                neighbor_y = y + j
                if neighbor_x < 0 or neighbor_x >= self.height or neighbor_y < 0 or neighbor_y >= self.width:
                    continue
                live_count += self.state[neighbor_x][neighbor_y]
        return live_count

    def render(self, drawer: Drawer):
        drawer.begin_render()
        
        for i in range(self.height):
            for j in range(self.width):
                drawer.draw_cell(self.state[i][j])

            drawer.next_line()
        
        drawer.end_render()

    def set_state(self, state):
        self.state = state

class WorldTester:
    def test1():
        world = World(3, 3)
        world.set_state([
            [0,0,0],
            [0,0,0],
            [0,0,0]
        ])
        world.step_forward()
        assert world.state == [
            [0,0,0],
            [0,0,0],
            [0,0,0]
        ], "Test 1 failed"

    def test2():   
        world = World(3, 3)
        world.set_state([
            [0,0,1],
            [0,1,1],
            [0,0,0]
        ])
        world.step_forward()
        assert world.state == [
            [0,1,1],
            [0,1,1],
            [0,0,0]
        ], "Test 2 failed"

if __name__ == "__main__":
    # Clear screen once at start
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()

    world = World(20, 15)
    world.generate()
    drawer = Drawer(world.width, world.height)
    world.render(drawer)

    while True:
        world.step_forward()
        world.render(drawer)
        sleep(0.5)

    


