# galactic-unicorn-new-year

A Happy New Year scene in MicroPython for the Pimoroni Galactic Unicorn (53 x 11 LEDs).

![The scene on 53 by 11 glowing LEDs: a countdown, a popping champagne bottle, fireworks and a scrolling HAPPY NEW YEAR!](docs/preview.gif)

The picture is drawn from the script's own frames, not filmed from a board. More at
[ernster.dev/galactic-unicorn-new-year](https://ernster.dev/galactic-unicorn-new-year/).

> **Commercial licences available.** galactic-unicorn-new-year is free and open source under the GPL-3.0. If those terms do not suit what you are building, such as a closed-source product, a commercial licence can be bought from me separately. It covers my own code; Pimoroni's firmware and MicroPython keep their own licences. See [commercial licensing](https://ernster.dev/commercial-licensing.html).

## What it shows

One cycle takes about half a minute, then starts again:

- **The countdown.** 10 down to 1, a second each, over a city at night with
  twinkling windows and stars. The last three numbers turn yellow, orange and red.
- **Midnight.** One fading flash; the cork flies out of a champagne bottle and the fizz
  follows. Two glasses fill, then clink. Fireworks burst overhead throughout.
- **The message.** HAPPY NEW YEAR! scrolls across in gold and white through falling
  confetti.

## Who it is for

Anyone with a Galactic Unicorn and a shelf to stand it on for New Year's Eve.

It is not a clock. The countdown runs from the moment the script starts and repeats
every cycle; it does not know when midnight is. To have it land on midnight, start it
about ten seconds before. It never uses Wi-Fi.

## Getting it running

Short version: Pimoroni's Galactic Unicorn firmware on the board; [Thonny](https://thonny.org/)
with its interpreter set to **MicroPython (Raspberry Pi Pico)**; open `main.py`; press Run.
Save it to the board as `main.py` to have it start on power-up.

The full setup (firmware, Thonny, choosing the interpreter, the PC preview) is in
[DEVELOPMENT.md](DEVELOPMENT.md).

The LUX + and LUX - buttons on the back set the brightness.

## Changing it

Everything tunable is a named setting near the top of `main.py`:

- **Speed:** `FRAME_MS` sets the pace of everything; the countdown stays at a second a
  number. The `*_FRAMES` settings change one thing at a time.
- **Message:** `MESSAGE` may use any character that has a picture in `FONT`: the letters
  A E H N P R W Y, every digit, `!` and space. `"HAPPY NEW YEAR 2000!"` works as it is,
  with any year. Add a 7-row picture to `FONT` for any other character.
- **Fireworks:** `LAUNCH_FRAMES` sets how often they go up (lower is more often);
  `FIREWORK_RGBS` holds their colours.
- **Pictures:** the city, the bottle and the glasses are text pictures, one character
  per LED; `.` is transparent, `w` is a window and each other letter's colour is in
  `COLOURS`.

## Documents

- [DEVELOPMENT.md](DEVELOPMENT.md): setting up, running, installing and previewing.
- [ARCHITECTURE.md](ARCHITECTURE.md): how the script is put together.
- [DECISIONS-TRADEOFFS.md](DECISIONS-TRADEOFFS.md): the choices behind it.
- [TESTING.md](TESTING.md): how it is checked.

## Other scenes for the same board

- **Birthday:** a cake with candles to blow out and presents full of balloons.
  [Repo](https://github.com/oernster/galactic-unicorn-birthday) |
  [site](https://ernster.dev/galactic-unicorn-birthday/)
- **Christmas:** Santa dancing between twinkling trees while a sleigh flies over.
  [Repo](https://github.com/oernster/galactic-unicorn-xmas) |
  [site](https://ernster.dev/galactic-unicorn-xmas/)
- **Easter:** a bunny hiding painted eggs, then chicks hatching from them.
  [Repo](https://github.com/oernster/galactic-unicorn-easter) |
  [site](https://ernster.dev/galactic-unicorn-easter/)
- **Halloween:** a witch, hovering ghosts and laughing jack-o'-lanterns.
  [Repo](https://github.com/oernster/galactic-unicorn-halloween) |
  [site](https://ernster.dev/galactic-unicorn-halloween/)
- **Valentine's Day:** Cupid, a beating heart and two lovebirds.
  [Repo](https://github.com/oernster/galactic-unicorn-valentine) |
  [site](https://ernster.dev/galactic-unicorn-valentine/)

## Supporting the project

This scene is free and stays free: no paid tier, no licence key and no feature held back
behind a donation. If it brightened your shelf, a donation supports my work on this and
[my other projects](https://ernster.dev).

<a href="https://www.paypal.com/ncp/payment/M7XJUDDW6MMA8"><img src="docs/donate.png" alt="Donate through PayPal" width="120"></a>

## Licence

GPL-3.0; see [LICENSE](LICENSE). Commercial licences are described at
[ernster.dev/commercial-licensing.html](https://ernster.dev/commercial-licensing.html).
