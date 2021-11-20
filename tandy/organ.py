from .util import colors, freqs

def tick(macropad):
    key = macropad.keys.events.get()
    if not key:
        return

    p = key.key_number
    if key.pressed:
        macropad.pixels[p] = colors[p]
        macropad.start_tone(freqs[p])
    else:
        macropad.pixels[p] = 0x000000
        macropad.stop_tone()
