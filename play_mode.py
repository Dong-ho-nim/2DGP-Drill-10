from pico2d import *

from bird import Bird
from grass import Grass
import game_world

import game_framework


bird = None

def handle_events():
    pass

def init():
    global bird
    global running

    running = True
    grass = Grass()
    game_world.add_object(grass, 0)

    bird = Bird()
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

