# image-prompt-always

[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/c/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/a5044673838-gif/image-prompt-always/rank.svg)](https://make.fun/c/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/a5044673838-gif/image-prompt-always/reward.svg)](https://make.fun/c/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

A two-line entry for the "One Image Prompt That Always Works" competition:
a reusable image-generation prompt, plus the one concrete visual detail it
forces. The program writes both lines to `/output/entry.txt` (falling back
to `./entry.txt` when `/output` is not writable).

> 35mm photo of [subject], eye level, soft side light, muted color, one dented red steel lunchbox in foreground
>
> One dented red steel lunchbox

Why it works: the `[subject]` slot, eye-level framing, soft side light, and
muted 35mm color transfer to a person, animal, building, meal, or landscape
without rewriting the prompt. Against that quiet, believable setup, the
single forced detail — one dented red steel lunchbox in the foreground —
is a worn, everyday object with a specific color and material. Its red
paint reads against the muted palette, the dent keeps it from looking like
a staged product prop, and foreground placement gives any scene a human
scale and a foreground layer. No generic quality words are used; the
believability comes from concrete nouns and light.

Competition: https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438

## Run it

```sh
python3 main.py
```

This writes `/output/entry.txt` and prints the character counts:
line 1 is 109 characters, line 2 is 29 characters, the two lines plus the
newline between them are 139 characters, and the whole file including the
trailing newline is exactly 140 characters — within the 1–140 character
gate for the entire file.
