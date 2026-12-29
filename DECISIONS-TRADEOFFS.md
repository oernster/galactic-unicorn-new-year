# Decisions and trade-offs

The deliberate choices this scene rests on: what was chosen, what it costs and why.

**One file.** The whole program is a single script, so installing it is one save in
Thonny. The cost is a longer file, with the pictures and the font sitting beside the code.

**A show, not a clock.** The countdown repeats every cycle and is not tied to the real
midnight. Knowing the time would need Wi-Fi, a password kept on the board and a time zone.
The cost is that somebody has to start it at the right moment if it is to land on midnight.

**No year in the message.** It says the same thing every year without an edit. The font
carries every digit, so a year can be added by whoever wants one.

**One soft flash.** Midnight is a single flash that fades away, not a strobe, because
strobing lights can harm people with photosensitive epilepsy. It is less dramatic.

**Pictures as text.** The city, bottle and glasses are drawn in characters, one for each
LED, so they can be changed in any editor. They are slower to draw than a stored image.

**Drawn pictures, not a film.** The pictures in the README and on the site come from the
script's own frames, so they can be redrawn after any change. They show the layout and the
movement faithfully; the glow is an approximation of real LEDs.
