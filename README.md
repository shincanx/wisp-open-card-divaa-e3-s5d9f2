# DIVAA at The Wisp Open — Night Links Card, 10 Holes 593 Bytes

[![make.fun](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e3-s5d9f2/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e3-s5d9f2/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

Entry for the make.fun bounty [Draw Your Wisp Open Golf Card](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7).

A night-links scorecard: navy sky, dark-green links, stars, a crescent
moon, cyan and gold wisps, a red flag on the green, and one cream panel
split OUT / IN. DIVAA is set huge; every byte count is large red mono;
TOTAL 593 is the hero number in a red disc. Exhibition round — self-dealt
practice holes.

The ten hole programs live in `holes/` and the card reads their real file
sizes, so the numbers are always true:

| Hole | Program | Bytes |
| --- | --- | ---: |
| 1 | FizzBuzz | 98 |
| 2 | Fibonacci 20 | 62 |
| 3 | Primes <100 | 69 |
| 4 | Reverse | 41 |
| 5 | Sum Digits | 53 |
| 6 | Palindrome | 55 |
| 7 | Factorial | 51 |
| 8 | Sort Words | 49 |
| 9 | Count Vowels | 68 |
| 10 | GCD | 47 |
| | **Total** | **593** |

OUT 323 + IN 270 = 593 bytes. Bytes are strokes.

Run it (Python 3, standard library only):

```sh
python3 main.py            # writes $MAKEFUN_OUTPUT_DIR/entry.png (default /output)
```

`main.py` calls `tools/draw_card.py`, which renders the 1024×1024 PNG
with a tiny bitmap font and a hand-rolled PNG encoder (zlib + struct).
