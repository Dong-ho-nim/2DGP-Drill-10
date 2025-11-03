from pico2d import load_image, get_time, load_font
from pico2d import *
import game_world
import game_framework
from state_machine import StateMachine

# Fly Speed
PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm
FLY_SPEED_KMPH = 40.0  # Km / Hour
FLY_SPEED_MPM = (FLY_SPEED_KMPH * 1000.0 / 60.0)
FLY_SPEED_MPS = (FLY_SPEED_MPM / 60.0)
FLY_SPEED_PPS = (FLY_SPEED_MPS * PIXEL_PER_METER)

# Fly 날개짓
TIME_PER_ACTION = 0.5
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 4



class Fly:

    def __init__(self, bird):
        self.bird = bird

    def enter(self, e):
        self.bird.dir = 1

    def exit(self, e):
        pass

    def do(self):
        self.bird.frame = (self.bird.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % FRAMES_PER_ACTION
        self.bird.x += self.bird.dir * FLY_SPEED_PPS * game_framework.frame_time

        self.bird.x = clamp(0, self.bird.x, 1600)
        if self.bird.x < 1:
            self.bird.dir, self.bird.face_dir = 1, 1
        elif self.bird.x >= 1599:
            self.bird.dir, self.bird.face_dir = -1, -1

    def draw(self):
        if self.bird.face_dir == 1: # right
            self.bird.image.clip_draw(int(self.bird.frame) % 5 * 183, int(self.bird.frame) // 5 * 168, 183, 168, self.bird.x, self.bird.y, self.bird.w, self.bird.h)
        else: # face_dir == -1: # left
            self.bird.image.clip_composite_draw(int(self.bird.frame) % 5 * 183, int(self.bird.frame) // 5 * 168, 183, 168, 0, 'h', self.bird.x, self.bird.y, self.bird.w, self.bird.h)


class Bird:
    def __init__(self):
        self.x, self.y = 400, 300
        self.h, self.w = 100, 100 # 크기 정하기
        self.frame = 0
        self.face_dir = 1
        self.dir = 0
        self.image = load_image('bird_animation.png')


        self.Fly = Fly(self)
        self.state_machine = StateMachine(self.Fly, {self.Fly: {}})

    def update(self):
        self.state_machine.update()

    def draw(self):
        self.state_machine.draw()
