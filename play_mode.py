from pico2d import *

from bird import Bird
from grass import Grass
import game_world
import random

import game_framework


birds = []

def handle_events():
    pass

def init():
    global birds
    global running

    running = True
    grass = Grass()
    game_world.add_object(grass, 0)

    birds = []
    for i in range(10):
        bird = Bird()
        bird.x = random.randint(500, 1000)
        bird.y = random.randint(130, 500)
        bird.w = 100
        bird.h = 100
        birds.append(bird)
        game_world.add_object(bird, 1)

def update():
    game_world.update()

def draw():
    clear_canvas()
    game_world.render()
    update_canvas()

def finish():
    game_world.clear()

def pause(): pass
def resume(): pass

