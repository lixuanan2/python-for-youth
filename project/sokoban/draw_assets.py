"""Draw the tiles the web front end uses: wall, floor, target, box, box on a target and the player, in the course's colours.

Run in project/: python3 sokoban/draw_assets.py   (writes sokoban/templates/web/assets/, then build.py ships them)
Standard library only, so nothing here is anyone else's picture. A teacher can replace the PNGs with their own: the
page only needs the same file names; it shows every tile as a square (48 x 48 here, scaled to fit the page).
"""
import math
import struct
import zlib
from pathlib import Path

OUT = Path(__file__).resolve().parent / "templates" / "web" / "assets"
T = 48
SAND, FLOOR, LINE = (0xF0, 0xEE, 0xE6), (0xFA, 0xF9, 0xF5), (0x3D, 0x3A, 0x35)
BRICK, MORTAR = (0x8A, 0x5A, 0x44), (0x6B, 0x45, 0x34)
CLAY, WOOD, OLIVE, SKIN = (0xC6, 0x61, 0x3F), (0xD8, 0x9A, 0x55), (0x5B, 0x6F, 0x45), (0x2F, 0x4B, 0x6E)


def png(path, width, height, pixel):
    """pixel(x, y) -> (r, g, b, a); written as an 8-bit RGBA PNG."""
    rows = b"".join(b"\0" + b"".join(bytes(pixel(x + 0.5, y + 0.5)) for x in range(width)) for y in range(height))
    chunk = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))


def cover(distance, half):
    """How much of a pixel a stroke covers, so the edges come out smooth."""
    return max(0.0, min(1.0, half - distance + 0.5))


def over(base, colour, amount):
    return tuple(round(b + (c - b) * amount) for b, c in zip(base, colour))


def box_dist(x, y, x0, y0, x1, y1):
    """Distance from a point to the edge of a rectangle (negative inside)."""
    dx, dy = max(x0 - x, 0, x - x1), max(y0 - y, 0, y - y1)
    outside = math.hypot(dx, dy)
    return outside if outside > 0 else -min(x - x0, x1 - x, y - y0, y1 - y)


def floor(x, y):
    edge = x < 1 or y < 1  # a faint grid line, so the floor reads as tiles
    return (over(FLOOR, SAND, 0.9) if edge else FLOOR) + (255,)


def wall(x, y):
    row = int(y // 12)
    shift = 12 if row % 2 else 0
    mortar = (y % 12) < 2 or ((x + shift) % 24) < 2
    return (MORTAR if mortar else BRICK) + (255,)


def target(x, y):
    base = floor(x, y)[:3]
    ring = cover(abs(math.hypot(x - 24, y - 24) - 11), 2.2)
    dot = cover(math.hypot(x - 24, y - 24), 3.5)
    return over(base, CLAY, max(ring, dot)) + (255,)


def crate(colour):
    def pixel(x, y):
        base = floor(x, y)[:3]
        inside = cover(box_dist(x, y, 7, 7, 41, 41), 0.5)
        frame = cover(abs(box_dist(x, y, 9, 9, 39, 39)), 2.5)
        slats = max(cover(abs((x - y)), 2.2), cover(abs(x + y - 48), 2.2)) if 10 < x < 38 and 10 < y < 38 else 0
        out = over(base, colour, inside)
        return over(out, LINE, max(frame, slats) * inside * 0.85) + (255,)
    return pixel


def player(x, y):
    base = floor(x, y)[:3]
    head = cover(math.hypot(x - 24, y - 15) - 7.5, 0.5)
    body = cover(box_dist(x, y, 14, 25, 34, 41) - 3, 0.5)
    eye = max(cover(math.hypot(x - 21, y - 14), 1.3), cover(math.hypot(x - 27, y - 14), 1.3))
    out = over(base, SKIN, max(head, body))
    return over(out, FLOOR, eye) + (255,)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, pixel in (("floor", floor), ("wall", wall), ("target", target), ("box", crate(WOOD)),
                        ("box_on", crate(OLIVE)), ("player", player)):
        png(OUT / (name + ".png"), T, T, pixel)
    for f in sorted(OUT.glob("*.png")):
        print("%s  %d bytes" % (f.relative_to(OUT.parents[3]), f.stat().st_size))


if __name__ == "__main__":
    main()
