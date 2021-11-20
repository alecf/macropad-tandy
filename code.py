import math
import random
import time

import displayio
import terminalio
from adafruit_display_shapes.rect import Rect
from adafruit_display_text import label
from adafruit_macropad import MacroPad

from tandy import repeat, organ
from adafruit_macropad import MacroPad

macropad = MacroPad()
macropad.display.auto_refresh = False
# macropad.display.auto_write = False
GROUP = displayio.Group()
APP_LABEL = label.Label(
    terminalio.FONT,
    text='',
    anchored_position=(macropad.display.width / 2, macropad.display.height / 2),
    anchor_point=(0.5, 0.5),
)
GROUP.append(APP_LABEL)

macropad.display.show(GROUP)

mode_names = [
    "Organ",
    "Song Writer",
    "Repeat",
    "Torpedo",
    "Tag-It",
    "Roulette",
    "Baseball",
    "Repeat Plus",
    "Treasure Hunt",
]
mode_id = 0
prev_mode_id = mode_id

mode = organ

def set_mode(mode_id):
  global mode
  if mode_id == 0:
    mode =organ
  elif mode_id == 2:
    mode = repeat
  else:
    mode = None
  APP_LABEL.text = mode_names[mode_id]
  macropad.display.refresh()

set_mode(0)

while True:
    mode_id = macropad.encoder % len(mode_names)
    if mode_id != prev_mode_id:
        prev_mode_id = mode_id
        set_mode(mode_id)
    # macropad.display_text(mode_names[mode])
    if mode:
      mode.tick(macropad)

