"""Draw DIVAA's Wisp Open night-links golf card (stdlib only).

Byte counts are read from the real hole programs in ../holes/, so the
card always shows the true size of each solution and their true total.
The scene: a navy night sky over dark-green links, stars, a crescent
moon, cyan and gold wisps drifting over the fairway, a red flag on the
green, and one big cream scorecard panel split OUT / IN with the byte
counts in large red mono numerals. DIVAA is set huge; TOTAL is the hero
number in a red disc. Rendered at 1024x1024 with a tiny 5x7 bitmap font
scaled up, encoded as PNG with zlib + struct and nothing else.
"""
import math
import os
import struct
import zlib

W = H = 1024
NAVY = (10, 18, 48)
NAVY2 = (16, 34, 74)
GREEN_D = (8, 44, 34)
GREEN = (14, 74, 52)
GREEN_L = (22, 102, 70)
CREAM = (250, 243, 222)
CREAM_D = (238, 226, 196)
INK = (24, 30, 44)
RED = (198, 32, 40)
GOLD = (244, 196, 84)
CYAN = (96, 224, 232)
WHITE = (255, 255, 255)
GREY = (110, 116, 128)

# 5x7 bitmap font, rows top to bottom, '#' = ink.
FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["#####", "...#.", "..#..", "...#.", "....#", "#...#", ".###."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    " ": ["....."] * 7,
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    "<": ["....#", "...#.", "..#..", ".#...", "..#..", "...#.", "....#"],
    "/": ["....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."],
    "'": ["..#..", "..#..", ".#...", ".....", ".....", ".....", "....."],
    "·": [".....", ".....", ".....", ".##..", ".##..", ".....", "....."],
}

HOLES = [
    ("1", "FIZZBUZZ", "01-fizzbuzz.wisp"),
    ("2", "FIBONACCI 20", "02-fibonacci20.wisp"),
    ("3", "PRIMES <100", "03-primes100.wisp"),
    ("4", "REVERSE", "04-reverse.wisp"),
    ("5", "SUM DIGITS", "05-sumdigits.wisp"),
    ("6", "PALINDROME", "06-palindrome.wisp"),
    ("7", "FACTORIAL", "07-factorial.wisp"),
    ("8", "SORT WORDS", "08-sortwords.wisp"),
    ("9", "COUNT VOWELS", "09-countvowels.wisp"),
    ("10", "GCD", "10-gcd.wisp"),
]


class Canvas:
    def __init__(self):
        self.px = bytearray(W * H * 3)

    def set(self, x, y, color):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            self.px[i:i + 3] = bytes(color)

    def blend(self, x, y, color, alpha):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            for k in range(3):
                self.px[i + k] = int(self.px[i + k] * (1 - alpha) + color[k] * alpha)

    def rect(self, x0, y0, x1, y1, color):
        for y in range(max(0, y0), min(H, y1)):
            base = y * W * 3
            row = bytes(color) * (min(W, x1) - max(0, x0))
            self.px[base + max(0, x0) * 3: base + min(W, x1) * 3] = row

    def disc(self, cx, cy, r, color, alpha=1.0):
        for y in range(cy - r, cy + r + 1):
            dx = int(math.sqrt(max(0, r * r - (y - cy) ** 2)))
            for x in range(cx - dx, cx + dx + 1):
                if alpha >= 1.0:
                    self.set(x, y, color)
                else:
                    self.blend(x, y, color, alpha)

    def ring(self, cx, cy, r, width, color):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                d = math.hypot(x - cx, y - cy)
                if r - width <= d <= r:
                    self.set(x, y, color)

    def rounded(self, x0, y0, x1, y1, r, color):
        self.rect(x0 + r, y0, x1 - r, y1, color)
        self.rect(x0, y0 + r, x1, y1 - r, color)
        for cx, cy in ((x0 + r, y0 + r), (x1 - r - 1, y0 + r),
                       (x0 + r, y1 - r - 1), (x1 - r - 1, y1 - r - 1)):
            self.disc(cx, cy, r, color)

    def line(self, x0, y0, x1, y1, color, width=2):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = int(x0 + (x1 - x0) * s / steps)
            y = int(y0 + (y1 - y0) * s / steps)
            self.disc(x, y, width, color)

    def text(self, x, y, s, scale, color, tracking=2):
        cx = x
        for ch in s.upper():
            glyph = FONT.get(ch, FONT[" "])
            for gy, row in enumerate(glyph):
                for gx, cell in enumerate(row):
                    if cell == "#":
                        self.rect(cx + gx * scale, y + gy * scale,
                                  cx + (gx + 1) * scale, y + (gy + 1) * scale, color)
            cx += (5 + tracking) * scale
        return cx - tracking * scale

    def text_w(self, s, scale, tracking=2):
        return len(s) * (5 + tracking) * scale - tracking * scale

    def text_c(self, cx, y, s, scale, color, tracking=2):
        self.text(cx - self.text_w(s, scale, tracking) // 2, y, s, scale, color, tracking)

    def text_r(self, x1, y, s, scale, color, tracking=2):
        self.text(x1 - self.text_w(s, scale, tracking), y, s, scale, color, tracking)


def hole_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    out = []
    for num, name, fname in HOLES:
        size = os.path.getsize(os.path.join(here, "..", "holes", fname))
        out.append((num, name, size))
    return out


def draw():
    c = Canvas()
    holes = hole_bytes()
    total = sum(b for _, _, b in holes)

    # Night sky gradient into dark links.
    for y in range(H):
        if y < 560:
            t = y / 560
            col = tuple(int(NAVY[k] + (NAVY2[k] - NAVY[k]) * t) for k in range(3))
        else:
            t = (y - 560) / (H - 560)
            col = tuple(int(GREEN_D[k] + (GREEN[k] - GREEN_D[k]) * t) for k in range(3))
        c.rect(0, y, W, y + 1, col)

    # Stars (deterministic scatter).
    seed = 1234567
    for _ in range(190):
        seed = (seed * 1103515245 + 12345) % (2 ** 31)
        x = seed % W
        seed = (seed * 1103515245 + 12345) % (2 ** 31)
        y = seed % 430
        r = 2 if seed % 7 == 0 else 1
        c.disc(x, y, r, (210, 225, 255) if seed % 3 else GOLD)

    # Crescent moon, top right corner clear of the title.
    c.disc(946, 76, 44, (246, 238, 205))
    c.disc(968, 62, 39, NAVY)

    # Rolling links silhouette + fairway stripes at the foot.
    for x in range(W):
        hill = int(880 + 46 * math.sin(x / 190.0) + 22 * math.sin(x / 67.0 + 1.7))
        for y in range(hill, H):
            stripe = GREEN_L if (x // 64) % 2 else GREEN
            t = (y - hill) / max(1, H - hill)
            col = tuple(int(stripe[k] * (0.55 + 0.45 * t)) for k in range(3))
            c.set(x, y, col)

    # Wisps: soft cyan and gold glows with bright cores and little tails.
    for cx, cy, col in ((52, 196, CYAN), (986, 246, GOLD), (40, 470, GOLD),
                        (984, 560, CYAN), (66, 96, GOLD), (958, 176, CYAN)):
        for r, a in ((46, 0.10), (32, 0.16), (20, 0.28), (11, 0.55)):
            c.disc(cx, cy, r, col, a)
        c.disc(cx, cy, 6, WHITE)
        for s in range(1, 26):
            c.blend(cx - s * 2, cy + int(7 * math.sin(s / 4.5)) + s // 2, col, 0.35)

    # Red flag on the green, bottom right below the panel.
    c.line(920, 896, 920, 978, WHITE, 3)
    for i in range(52):
        hgt = int(32 * (1 - i / 52))
        c.rect(920, 896 + (32 - hgt) // 2, 921 + i, 896 + (32 - hgt) // 2 + hgt, RED)
    c.disc(920, 982, 12, (6, 30, 24))
    c.disc(884, 984, 9, WHITE)

    # Header: tournament, giant name, exhibition label.
    c.text_c(512, 44, "THE WISP OPEN", 6, GOLD, tracking=4)
    c.line(212, 104, 812, 104, GOLD, 2)
    c.text_c(512, 122, "DIVAA", 21, CREAM, tracking=3)
    c.text_c(512, 282, "EXHIBITION ROUND · SELF-DEALT PRACTICE HOLES", 3, CYAN, tracking=2)

    # Cream scorecard panel.
    c.rounded(64, 330, 960, 884, 28, CREAM)
    c.rounded(64, 330, 960, 884, 28, CREAM)
    c.ring(512, 330, 1, 1, CREAM)
    for x in range(92, 932):
        c.set(x, 338, CREAM_D)
        c.set(x, 876, CREAM_D)
    c.text(104, 362, "HOLE", 4, GREY)
    c.text(520, 362, "HOLE", 4, GREY)
    c.text_r(476, 362, "BYTES", 4, GREY)
    c.text_r(920, 362, "BYTES", 4, GREY)
    c.text_c(290, 362 - 0, "", 4, GREY)
    c.rect(104, 398, 476, 402, INK)
    c.rect(520, 398, 920, 402, INK)
    c.rect(508, 356, 512, 792, CREAM_D)

    # OUT / IN column banners.
    c.rounded(104, 412, 200, 452, 8, GREEN)
    c.text_c(152, 421, "OUT", 4, CREAM)
    c.rounded(520, 412, 596, 452, 8, GREEN)
    c.text_c(558, 421, "IN", 4, CREAM)
    out_total = sum(b for _, _, b in holes[:5])
    in_total = total - out_total
    c.text_r(476, 421, str(out_total), 4, GREY)
    c.text_r(920, 421, str(in_total), 4, GREY)

    # Hole rows: number chip, name, big red mono bytes.
    for i, (num, name, size) in enumerate(holes):
        col = 0 if i < 5 else 1
        row = i % 5
        x0 = 104 if col == 0 else 520
        x1 = 476 if col == 0 else 920
        y = 470 + row * 66
        if row % 2 == 0:
            c.rounded(x0 - 8, y - 8, x1 + 8, y + 52, 10, (244, 234, 205))
        c.disc(x0 + 22, y + 22, 21, NAVY2)
        c.text_c(x0 + 22, y + 12, num, 3, CREAM, tracking=1)
        c.text(x0 + 56, y + 11, name, 3, INK, tracking=1)
        c.text_r(x1, y + 1, str(size), 6, RED, tracking=2)

    # TOTAL hero: red disc overlapping the panel foot, centre.
    c.rect(104, 806, 920, 810, INK)
    c.text(104, 832, "10 HOLES SOLVED", 3, INK)
    c.text_r(920, 828, "STROKES", 4, INK)
    c.disc(512, 852, 92, RED)
    c.ring(512, 852, 92, 5, CREAM)
    c.ring(512, 852, 80, 2, GOLD)
    c.text_c(512, 790, "TOTAL", 3, CREAM, tracking=3)
    c.text_c(512, 820, str(total), 8, WHITE, tracking=2)
    c.text_c(512, 884, "BYTES", 3, CREAM, tracking=3)

    # Footer line on the links.
    c.text_c(512, 972, "NIGHT LINKS · EVERY BYTE COUNTS", 3, (190, 230, 205), tracking=2)
    return c, total


def png_bytes(canvas):
    raw = b"".join(b"\x00" + bytes(canvas.px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    canvas, total = draw()
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(png_bytes(canvas))
    print(f"wrote {path} total={total}")


if __name__ == "__main__":
    main()
