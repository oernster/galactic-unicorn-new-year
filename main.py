# A countdown over a city at night, a popping champagne bottle,
# clinking glasses, fireworks and a scrolling Happy New Year message
# for the Pimoroni Galactic Unicorn (53 x 11 LEDs), MicroPython.
# Brightness: the LUX + and LUX - buttons on the back.

import math
import random
import time

from galactic import GalacticUnicorn
from picographics import DISPLAY_GALACTIC_UNICORN, PicoGraphics

gu = GalacticUnicorn()
graphics = PicoGraphics(display=DISPLAY_GALACTIC_UNICORN)
WIDTH = GalacticUnicorn.WIDTH
HEIGHT = GalacticUnicorn.HEIGHT

# ---- Timing (one frame is FRAME_MS milliseconds) ----
FRAME_MS = 50
MS_PER_SECOND = 1000
COUNT_FRAMES = MS_PER_SECOND // FRAME_MS   # frames per countdown number
PARTY_FRAMES = 260          # frames of fireworks before the message
FLASH_FRAMES = 8            # frames the midnight flash takes to fade
LAUNCH_FRAMES = 8           # frames between firework launches
BURST_FRAMES = 18           # frames a firework burst lasts
FILL_FRAMES = 14            # frames for each level of champagne in a glass
CLINK_FRAMES = 12           # frames the glasses stay together, then apart
FIZZ_FRAMES = 110           # frames the bottle foams for after the pop
TWINKLE_FRAMES = 10         # frames between window and star changes
CONFETTI_STEP_FRAMES = 3    # frames per confetti fall step
TEXT_STEP_FRAMES = 1        # frames per one-pixel message move
TEXT_SHIMMER_FRAMES = 5     # frames between letter colour changes

# ---- Look ----
MESSAGE = "HAPPY NEW YEAR!"
COUNT_FROM = 10
LETTER_GAP = 1              # blank columns between letters
WINDOW_CHANCE = 0.65        # share of windows lit at any moment
STARS = 7
CONFETTI = 16
START_BRIGHTNESS = 0.5
BRIGHTNESS_STEP = 0.01

# ---- Movement (pixels per frame, unless it says otherwise) ----
ROCKET_SPEED = 0.7
BURST_RADIUS = 4.6          # pixels
BURST_SPARKS = 12           # sparks in the outer ring of a burst
INNER_RING = 0.5            # inner ring size, as a share of the outer one
SPARK_DROOP = 1.2           # pixels a spark sinks by the end of a burst
FADE_LEVELS = 5             # brightness steps a burst fades through
CORK_SPEED = (0.8, -0.9)
CORK_GRAVITY = 0.035
FIZZ_SPREAD = 0.35
FIZZ_LIFT = 0.75
FIZZ_GRAVITY = 0.07

# One character per LED; "." is transparent.
COLOURS = {
    "B": (12, 16, 60),      # buildings
    "D": (30, 12, 55),      # buildings behind
    "g": (0, 85, 25),       # bottle
    "L": (235, 215, 150),   # bottle label
    "F": (255, 170, 0),     # gold foil
    "C": (170, 95, 35),     # cork
    "c": (75, 105, 130),    # glass
    "h": (255, 150, 0),     # champagne
}
GROUND_RGB = (35, 35, 60)
WINDOW_RGB = (255, 165, 30)
STAR_RGB = (70, 70, 95)
FLASH_RGB = (255, 235, 190)
CLINK_RGB = (255, 255, 255)
FIZZ_RGBS = [(255, 255, 255), (255, 215, 110), (255, 170, 30)]
FIREWORK_RGBS = [(255, 30, 20), (255, 180, 0), (0, 230, 70),
                 (0, 130, 255), (190, 40, 255), (255, 40, 140)]
CONFETTI_RGBS = [(110, 0, 20), (0, 45, 110), (0, 85, 25), (90, 0, 90)]
TEXT_RGBS = [(255, 170, 0), (255, 225, 120), (255, 255, 255), (255, 225, 120)]
COUNT_RGB = (120, 190, 255)
LAST_COUNT_RGBS = {3: (255, 200, 0), 2: (255, 100, 0), 1: (255, 20, 0)}

# "w" is a window: lit or dark by chance.
CITY_LEFT = [
    "....D.......",
    "....D....BBB",
    "BBB.BBB..BwB",
    "BwBDBwB.DBBB",
    "BBBDBBBDDBwB",
    "BwBDBwBDDBBB",
]
CITY_RIGHT = [
    "..D....",
    "..BBB..",
    "..BwB..",
    "DDBBBBB",
    "DDBwBwB",
    "DDBBBBB",
]
BOTTLE = [
    ".F.",
    ".g.",
    "ggg",
    "gLg",
    "gLg",
    "ggg",
]
GLASS = [
    "c...c",
    "c...c",
    ".c.c.",
    "..c..",
    "..c..",
    ".ccc.",
]
# Champagne inside a glass, lowest level first: (y, first x, width).
GLASS_LEVELS = [(2, 2, 1), (1, 1, 3), (0, 1, 3)]

# 7-row font: the letters the message needs, plus every digit; "#" is lit.
FONT = {
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "0": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "1": [".#.", "##.", ".#.", ".#.", ".#.", ".#.", "###"],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["#..#.", "#..#.", "#..#.", "#####", "...#.", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    "!": ["#", "#", "#", "#", "#", ".", "#"],
    " ": ["..", "..", "..", "..", "..", "..", ".."],
}
FONT_H = len(FONT["H"])

# ---- Layout ----
GROUND_Y = HEIGHT - 1
CITY_Y = GROUND_Y - len(CITY_LEFT)
CITY_RIGHT_X = WIDTH - len(CITY_RIGHT[0])
BOTTLE_X = 14
BOTTLE_Y = GROUND_Y - len(BOTTLE)
BOTTLE_MOUTH = (BOTTLE_X + 1, BOTTLE_Y - 1)
GLASS_Y = GROUND_Y - len(GLASS)
GLASS_W = len(GLASS[0])
GLASS_XS = (33, 40)
CLINK_SPOT = ((GLASS_XS[0] + GLASS_XS[1] + GLASS_W) // 2, GLASS_Y - 1)
COUNT_X = 25                # centre column of the countdown
TEXT_Y = (GROUND_Y - FONT_H + 1) // 2   # centred in the sky
FIREWORK_MARGIN = 4         # columns kept clear of launches at each side
APEX_ROWS = (2, 5)          # fireworks burst from the first row up to the second


def pen(rgb, share=1):
    """A pen for a colour, dimmed to the given share of full strength."""
    return graphics.create_pen(*[int(part * share) for part in rgb])


def fade_pens(rgb):
    """Pens for a colour from full strength down, one for each fade level."""
    return [pen(rgb, (FADE_LEVELS - level) / FADE_LEVELS)
            for level in range(FADE_LEVELS)]


# Every pen is made once, here, so that no frame has to make one.
PENS = {ch: pen(rgb) for ch, rgb in COLOURS.items()}
BLACK = pen((0, 0, 0))
GROUND = pen(GROUND_RGB)
WINDOW = pen(WINDOW_RGB)
STAR = pen(STAR_RGB)
CLINK = pen(CLINK_RGB)
FIZZ_PENS = [pen(rgb) for rgb in FIZZ_RGBS]
FIREWORK_FADES = [fade_pens(rgb) for rgb in FIREWORK_RGBS]
CONFETTI_PENS = [pen(rgb) for rgb in CONFETTI_RGBS]
TEXT_PENS = [pen(rgb) for rgb in TEXT_RGBS]
COUNT_PEN = pen(COUNT_RGB)
LAST_COUNT_PENS = {number: pen(rgb) for number, rgb in LAST_COUNT_RGBS.items()}
FLASH_PENS = [pen(FLASH_RGB, (FLASH_FRAMES - frame) / FLASH_FRAMES)
              for frame in range(FLASH_FRAMES)]

SPARK_DIRECTIONS = [(math.cos(2 * math.pi * n / BURST_SPARKS),
                     math.sin(2 * math.pi * n / BURST_SPARKS))
                    for n in range(BURST_SPARKS)]


def build_text(text):
    """Lit pixels of some text as (x, y, letter number), plus its width."""
    pixels = []
    x = 0
    for number, letter in enumerate(text):
        glyph = FONT[letter]
        for dy, row in enumerate(glyph):
            for dx, ch in enumerate(row):
                if ch == "#":
                    pixels.append((x + dx, dy, number))
        x += len(glyph[0]) + LETTER_GAP
    return pixels, x - LETTER_GAP


def find_windows():
    """Every window in the city, as (x, y)."""
    found = []
    for city, city_x in ((CITY_LEFT, 0), (CITY_RIGHT, CITY_RIGHT_X)):
        for dy, row in enumerate(city):
            for dx, ch in enumerate(row):
                if ch == "w":
                    found.append((city_x + dx, CITY_Y + dy))
    return found


MESSAGE_PIXELS, MESSAGE_W = build_text(MESSAGE)
COUNT_TEXTS = {number: build_text(str(number))
               for number in range(1, COUNT_FROM + 1)}
WINDOWS = find_windows()


def dot(x, y):
    """Light one LED in the current pen; anything off the display is skipped."""
    px = round(x)
    py = round(y)
    if 0 <= px < WIDTH and 0 <= py < HEIGHT:
        graphics.pixel(px, py)


def draw_sprite(rows, x, y):
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch in PENS:
                graphics.set_pen(PENS[ch])
                dot(x + dx, y + dy)


def clear_sky():
    graphics.set_pen(BLACK)
    graphics.clear()


def draw_ground():
    graphics.set_pen(GROUND)
    graphics.line(0, GROUND_Y, WIDTH, GROUND_Y)


class City:
    """The buildings, their windows and the stars above them."""

    def __init__(self):
        self.lit = []
        self.stars = []

    def twinkle(self, frame):
        if frame % TWINKLE_FRAMES == 0:
            self.lit = [w for w in WINDOWS if random.random() < WINDOW_CHANCE]
            self.stars = [(random.randrange(WIDTH), random.randrange(CITY_Y))
                          for _ in range(STARS)]

    def draw_stars(self):
        graphics.set_pen(STAR)
        for x, y in self.stars:
            dot(x, y)

    def draw_buildings(self):
        draw_ground()
        draw_sprite(CITY_LEFT, 0, CITY_Y)
        draw_sprite(CITY_RIGHT, CITY_RIGHT_X, CITY_Y)
        graphics.set_pen(WINDOW)
        for x, y in self.lit:
            dot(x, y)


class Firework:
    """A rocket that climbs, then bursts into two fading rings of sparks."""

    def __init__(self):
        self.x = random.randrange(FIREWORK_MARGIN, WIDTH - FIREWORK_MARGIN)
        self.y = GROUND_Y
        self.apex = random.randrange(*APEX_ROWS)
        self.outer = random.choice(FIREWORK_FADES)
        self.inner = random.choice(FIREWORK_FADES)
        self.age = 0        # frames since the burst; 0 while climbing

    def step(self):
        if self.y > self.apex:
            self.y -= ROCKET_SPEED
        else:
            self.age += 1

    def is_over(self):
        return self.age >= BURST_FRAMES

    def draw(self):
        if self.age == 0:
            graphics.set_pen(self.outer[0])
            dot(self.x, self.y)
            graphics.set_pen(self.outer[-1])
            dot(self.x, self.y + 1)
            return
        spent = self.age / BURST_FRAMES
        level = int(spent * FADE_LEVELS)
        radius = BURST_RADIUS * (1 - (1 - spent) * (1 - spent))
        middle = self.y + SPARK_DROOP * spent * spent
        for pens, reach in ((self.inner, radius * INNER_RING),
                            (self.outer, radius)):
            graphics.set_pen(pens[level])
            for dx, dy in SPARK_DIRECTIONS:
                dot(self.x + dx * reach, middle + dy * reach)


class Drop:
    """Something thrown in the air: the cork or a drop of fizz."""

    def __init__(self, vx, vy, gravity, drop_pen):
        self.x, self.y = BOTTLE_MOUTH
        self.vx = vx
        self.vy = vy
        self.gravity = gravity
        self.pen = drop_pen

    def step(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += self.gravity

    def is_down(self):
        return self.y >= GROUND_Y

    def draw(self):
        graphics.set_pen(self.pen)
        dot(self.x, self.y)


def new_fizz():
    sideways = (random.random() - 0.5) * 2 * FIZZ_SPREAD
    return Drop(sideways, -random.random() * FIZZ_LIFT, FIZZ_GRAVITY,
                random.choice(FIZZ_PENS))


def draw_glasses(filled, together, frame):
    """Both glasses with so many levels of champagne in, touching or apart."""
    for x in (GLASS_XS[0] + together, GLASS_XS[1] - together):
        draw_sprite(GLASS, x, GLASS_Y)
        graphics.set_pen(PENS["h"])
        for dy, first, width in GLASS_LEVELS[:filled]:
            for dx in range(first, first + width):
                dot(x + dx, GLASS_Y + dy)
        if filled:
            # One bubble in the top level.
            dy, first, width = GLASS_LEVELS[filled - 1]
            graphics.set_pen(FIZZ_PENS[0])
            dot(x + first + (frame // 2) % width, GLASS_Y + dy)


def check_buttons():
    if gu.is_pressed(GalacticUnicorn.SWITCH_BRIGHTNESS_UP):
        gu.adjust_brightness(BRIGHTNESS_STEP)
    if gu.is_pressed(GalacticUnicorn.SWITCH_BRIGHTNESS_DOWN):
        gu.adjust_brightness(-BRIGHTNESS_STEP)


def show(started):
    """Put the finished frame on the LEDs; wait out the rest of its time."""
    check_buttons()
    gu.update(graphics)
    spent = time.ticks_diff(time.ticks_ms(), started)
    time.sleep_ms(max(0, FRAME_MS - spent))


def countdown(city):
    """The numbers down to 1, with the bottle still corked."""
    for frame in range(COUNT_FROM * COUNT_FRAMES):
        started = time.ticks_ms()
        number = COUNT_FROM - frame // COUNT_FRAMES
        clear_sky()
        city.twinkle(frame)
        city.draw_stars()
        city.draw_buildings()
        draw_sprite(BOTTLE, BOTTLE_X, BOTTLE_Y)
        graphics.set_pen(PENS["C"])
        dot(*BOTTLE_MOUTH)
        draw_glasses(0, 0, frame)
        pixels, width = COUNT_TEXTS[number]
        graphics.set_pen(LAST_COUNT_PENS.get(number, COUNT_PEN))
        for dx, dy, _ in pixels:
            dot(COUNT_X - width // 2 + dx, TEXT_Y + dy)
        show(started)


def party(city):
    """Midnight: a flash, the cork, the fizz, the glasses and the fireworks."""
    fireworks = []
    drops = [Drop(CORK_SPEED[0], CORK_SPEED[1], CORK_GRAVITY, PENS["C"])]
    for frame in range(PARTY_FRAMES):
        started = time.ticks_ms()
        clear_sky()
        if frame < FLASH_FRAMES:
            graphics.set_pen(FLASH_PENS[frame])
            graphics.clear()
        if frame % LAUNCH_FRAMES == 0:
            fireworks.append(Firework())
        for firework in fireworks:
            firework.step()
        fireworks = [f for f in fireworks if not f.is_over()]
        if frame < FIZZ_FRAMES:
            drops.append(new_fizz())
        for drop in drops:
            drop.step()
        drops = [d for d in drops if not d.is_down()]

        city.twinkle(frame)
        for firework in fireworks:
            firework.draw()
        city.draw_buildings()
        draw_sprite(BOTTLE, BOTTLE_X, BOTTLE_Y)
        for drop in drops:
            drop.draw()
        filled = min(frame // FILL_FRAMES, len(GLASS_LEVELS))
        full = filled == len(GLASS_LEVELS)
        together = (frame // CLINK_FRAMES) % 2 if full else 0
        draw_glasses(filled, together, frame)
        if together:
            graphics.set_pen(CLINK)
            dot(*CLINK_SPOT)
        show(started)


def new_confetti(y):
    return [random.randrange(WIDTH), y, random.choice(CONFETTI_PENS)]


def message():
    """The message scrolls right to left through falling confetti."""
    confetti = [new_confetti(random.randrange(GROUND_Y)) for _ in range(CONFETTI)]
    text_x = WIDTH
    frame = 0
    while text_x >= -MESSAGE_W:
        started = time.ticks_ms()
        clear_sky()
        if frame % CONFETTI_STEP_FRAMES == 0:
            for number, (x, y, piece_pen) in enumerate(confetti):
                if y + 1 >= GROUND_Y:
                    confetti[number] = new_confetti(0)
                else:
                    x = (x + random.choice((-1, 0, 1))) % WIDTH
                    confetti[number] = [x, y + 1, piece_pen]
        for x, y, piece_pen in confetti:
            graphics.set_pen(piece_pen)
            dot(x, y)
        draw_ground()
        shimmer = frame // TEXT_SHIMMER_FRAMES
        for dx, dy, number in MESSAGE_PIXELS:
            if 0 <= text_x + dx < WIDTH:
                graphics.set_pen(TEXT_PENS[(number + shimmer) % len(TEXT_PENS)])
                dot(text_x + dx, TEXT_Y + dy)
        show(started)
        frame += 1
        if frame % TEXT_STEP_FRAMES == 0:
            text_x -= 1


def main():
    gu.set_brightness(START_BRIGHTNESS)
    city = City()
    while True:
        countdown(city)
        party(city)
        message()


main()
