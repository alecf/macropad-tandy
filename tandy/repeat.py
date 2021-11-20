import displayio
import terminalio
import math
import random
from adafruit_display_shapes.rect import Rect
from adafruit_display_text import label
import time

from .util import colors, freqs

# modes
PLAYING = "playing"
LISTENING = "listening"

computer_sequence = []
player_sequence = []

mode = PLAYING


def tick(macropad):
    global mode
    key = macropad.keys.events.get()

    if mode == PLAYING:
        next_key = random.randint(0, 11)
        computer_sequence.append(next_key)
        print("Playing sequence...", computer_sequence)
        for p in computer_sequence:
            macropad.pixels[p] = colors[p]
            macropad.start_tone(freqs[p])
            time.sleep(0.5)
            macropad.pixels[p] = 0x000000
            macropad.stop_tone()
            time.sleep(0.5)
        mode = LISTENING
        player_sequence.clear()
        time.sleep(1.0)
    elif mode == LISTENING:
        if not key or not key.pressed:
            if key:
                print("Ignoring ", key.key_number, " and ppressed=", key.pressed)
            return
        next_key = key.key_number
        print("User pressed ", key.key_number, key)
        player_sequence.append(next_key)
        macropad.pixels[next_key] = colors[next_key]
        macropad.start_tone(freqs[next_key])
        time.sleep(0.5)
        macropad.pixels[next_key] = 0x000000
        macropad.stop_tone()
        computer_slice = computer_sequence[: len(player_sequence)]
        print("Comp p = ", player_sequence, " to c = ", computer_slice)
        if computer_slice == player_sequence:
            if len(player_sequence) == len(computer_sequence):
                print("Match! going back to playing")
                time.sleep(0.5)
                mode = PLAYING
            return
        # user failed!
        macropad.start_tone(196)
        time.sleep(1)
        mode = PLAYING
        macropad.stop_tone()
        computer_sequence.clear()
        player_sequence.clear()
