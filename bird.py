from pico2d import load_image, get_time, load_font

import game_world
import game_framework
from state_machine import StateMachine

# Fly Speed
PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm
RUN_SPEED_KMPH = 40.0  # Km / Hour
RUN_SPEED_MPM = (Fly_SPEED_KMPH * 1000.0 / 60.0)
RUN_SPEED_MPS = (Fly_SPEED_MPM / 60.0)
RUN_SPEED_PPS = (Fly_SPEED_MPS * PIXEL_PER_METER)

# Fly 날개짓
TIME_PER_ACTION = 0.5
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14



class Fly:

    def __init__(self, bird):
        self.bird = bird

    def enter(self, e):
        self.bird.dir = 1

    def exit(self, e):
        pass

    def do(self):
        self.bird.frame = (self.bir.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 8
        if get_time() - self.boy.wait_time > 3:
            self.boy.state_machine.handle_state_event(('TIMEOUT', None))

    def draw(self):
        if self.boy.face_dir == 1: # right
            self.boy.image.clip_draw(int(self.boy.frame) * 100, 300, 100, 100, self.boy.x, self.boy.y)
        else: # face_dir == -1: # left
            self.boy.image.clip_draw(int(self.boy.frame) * 100, 200, 100, 100, self.boy.x, self.boy.y)


class Bird:
    def __init__(self):
        self.x, self.y = 400, 300
        self.h, self.w = 100, 50 # 크기 정하기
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

