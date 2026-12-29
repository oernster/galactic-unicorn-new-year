# Architecture

One MicroPython script, `main.py`, with a few PC tools beside it that run the same script.

## Rules it keeps

- **`main.py` stands alone.** It imports only MicroPython's own modules and Pimoroni's
  `galactic` and `picographics`, so installing it is copying one file.
- **Settings at the top.** Speeds, colours, pictures and text are named settings above the
  code; no drawing code holds a bare number for one of them.
- **Every pen is made once, at the start.** No frame creates one.
- **Nothing is drawn off the display.** Every single pixel goes through `dot()`, which
  skips anything outside 53 x 11; the ground is one line across the full width. The
  preview's stand-in display fails on a pixel that is off it.
- **The tools never copy the script.** The preview and the pictures come from running
  `main.py` itself.

## One cycle

`main()` repeats three acts, each a loop that draws one frame at a time:

| Act | What it draws |
| --- | --- |
| `countdown()` | Stars, city, corked bottle, empty glasses and the current number. |
| `party()` | The flash, fireworks, city, bottle, cork, fizz and the glasses filling, then clinking. |
| `message()` | Confetti and the scrolling text. |

Each frame is drawn back to front, so later things cover earlier ones. `show()` then reads
the brightness buttons, puts the frame on the LEDs and sleeps for whatever is left of
`FRAME_MS`, so drawing time does not slow the countdown unless a frame takes longer than
that to draw.

## The parts

- `City`: the buildings, which windows are lit and where the stars are.
- `Firework`: a rocket that climbs, then bursts into two rings that slow, sink and fade
  through `FADE_LEVELS` steps.
- `Drop`: the cork or a drop of fizz, thrown up and pulled back down.
- `build_text()`: turns text into lit pixels from `FONT`, once, at the start.

## The PC tools

`preview/runner.py` puts `preview/stubs/` ahead of everything else on the import path,
replaces MicroPython's clock with one that never moves and runs `main.py` until it has the
number of frames asked for. `preview.py` prints those frames; `render.py` draws them as LEDs.

See also [DECISIONS-TRADEOFFS.md](DECISIONS-TRADEOFFS.md), [DEVELOPMENT.md](DEVELOPMENT.md)
and [TESTING.md](TESTING.md).
