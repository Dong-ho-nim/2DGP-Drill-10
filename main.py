from pico2d import open_canvas, delay, close_canvas
import game_world
from bird import Bird

open_canvas(1600, 600)
def enter():
    for i in range(10):
        bird = Bird()
    game_world.add_object(bird)
close_canvas()

