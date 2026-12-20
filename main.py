"""World's Worst Guard Dog: The Snack Heist, a wordless picture.

A beaming guard dog stands on its hind legs and holds an open snack bag
up to a raccoon on the kitchen counter, whose cheeks are already stuffed.
Writes /output/entry.png (override the directory with OUTPUT_DIR).
Deterministic: every run produces the same bytes.
"""

import os

from PIL import Image, ImageDraw

INK = (74, 48, 32)
WALL = (250, 233, 197)
FLOOR = (216, 160, 102)
COUNTER = (150, 96, 58)
CABINET = (64, 128, 122)
DOG = (240, 178, 84)
DOG_DARK = (196, 128, 54)
CREAM = (255, 240, 210)
PINK = (244, 130, 140)
GREY = (140, 146, 154)
GREY_DARK = (84, 90, 100)
GLASS = (190, 224, 230)
COOKIE = (196, 132, 70)
BAG = (214, 72, 64)


def draw() -> Image.Image:
    img = Image.new("RGB", (1024, 1024), WALL)
    d = ImageDraw.Draw(img)

    # Kitchen: floor, counter slab and cabinets.
    d.rectangle([0, 780, 1024, 1024], fill=FLOOR)
    d.rectangle([470, 478, 1024, 540], fill=COUNTER, outline=INK, width=8)
    d.rectangle([500, 540, 1024, 800], fill=CABINET, outline=INK, width=8)
    d.line([690, 540, 690, 800], fill=INK, width=6)
    d.line([870, 540, 870, 800], fill=INK, width=6)
    for x in (640, 820, 960):
        d.ellipse([x - 14, 650, x + 14, 678], fill=CREAM, outline=INK, width=5)

    # Wagging tail with motion arcs, behind the dog.
    d.arc([20, 560, 260, 820], start=95, end=215, fill=DOG_DARK, width=44)
    for box in ([8, 540, 150, 700], [8, 620, 130, 770]):
        d.arc(box, start=100, end=205, fill=INK, width=9)

    # Dog body, standing on hind legs and leaning toward the counter.
    d.ellipse([190, 450, 540, 900], fill=DOG, outline=INK, width=9)
    d.ellipse([265, 560, 465, 870], fill=CREAM)
    d.ellipse([205, 855, 360, 935], fill=DOG, outline=INK, width=8)
    d.ellipse([395, 855, 555, 935], fill=DOG, outline=INK, width=8)
    for x in (265, 305, 465, 505):
        d.line([x, 890, x, 922], fill=INK, width=6)

    # Raised front legs holding the snack bag up to the counter.
    d.line([455, 560, 640, 455], fill=DOG, width=78)
    d.line([470, 650, 665, 545], fill=DOG, width=78)
    d.line([455, 560, 640, 455], fill=INK, width=6)
    # Open snack bag, tilted toward the raccoon.
    d.polygon([(600, 360), (745, 395), (715, 585), (575, 545)],
              fill=BAG, outline=INK, width=8)
    d.polygon([(600, 360), (745, 395), (730, 445), (590, 410)],
              fill=(255, 205, 90), outline=INK, width=6)
    # Cookies spilling out of the open top toward the raccoon.
    for cx, cy in ((640, 355), (695, 370), (670, 325)):
        d.ellipse([cx - 27, cy - 27, cx + 27, cy + 27], fill=COOKIE,
                  outline=INK, width=6)
        for dx, dy in ((-10, -6), (8, 6)):
            d.ellipse([cx + dx, cy + dy, cx + dx + 9, cy + dy + 9], fill=INK)
    d.ellipse([588, 470, 648, 530], fill=DOG, outline=INK, width=8)
    d.ellipse([655, 525, 718, 588], fill=DOG, outline=INK, width=8)

    # Dog head: floppy ears, beaming face, tongue out.
    d.polygon([(205, 250), (120, 300), (165, 520), (265, 470)],
              fill=DOG_DARK, outline=INK, width=8)
    d.polygon([(455, 240), (545, 300), (500, 510), (405, 460)],
              fill=DOG_DARK, outline=INK, width=8)
    d.ellipse([175, 165, 505, 505], fill=DOG, outline=INK, width=9)
    d.ellipse([245, 345, 445, 500], fill=CREAM, outline=INK, width=7)
    d.ellipse([305, 360, 390, 420], fill=INK)
    d.arc([265, 405, 425, 510], start=15, end=165, fill=INK, width=10)
    d.polygon([(320, 462), (375, 462), (368, 545), (328, 545)],
              fill=PINK, outline=INK, width=6)
    d.line([348, 475, 348, 535], fill=INK, width=5)
    # Happy closed eyes.
    d.arc([225, 270, 300, 330], start=195, end=345, fill=INK, width=12)
    d.arc([385, 270, 460, 330], start=195, end=345, fill=INK, width=12)
    d.ellipse([205, 340, 260, 385], fill=(250, 190, 130))
    d.ellipse([425, 340, 480, 385], fill=(250, 190, 130))

    # Raccoon on the counter, cheeks stuffed, paws in the bag.
    # Striped tail curling up behind it on the counter.
    d.arc([885, 300, 1045, 520], start=285, end=100, fill=GREY, width=54)
    d.arc([885, 300, 1045, 520], start=330, end=20, fill=GREY_DARK, width=54)
    d.arc([885, 300, 1045, 520], start=45, end=85, fill=GREY_DARK, width=54)
    d.ellipse([745, 320, 955, 500], fill=GREY, outline=INK, width=8)
    d.ellipse([795, 390, 905, 495], fill=(205, 210, 216))
    d.polygon([(770, 235), (745, 150), (825, 190)], fill=GREY,
              outline=INK, width=7)
    d.polygon([(905, 225), (945, 145), (965, 240)], fill=GREY,
              outline=INK, width=7)
    d.ellipse([745, 185, 965, 385], fill=(205, 210, 216),
              outline=INK, width=8)
    # Bandit mask.
    d.polygon([(750, 255), (960, 245), (945, 325), (765, 335)],
              fill=GREY_DARK)
    d.ellipse([800, 268, 838, 306], fill=(255, 255, 255))
    d.ellipse([880, 265, 918, 303], fill=(255, 255, 255))
    d.ellipse([812, 278, 828, 296], fill=INK)
    d.ellipse([892, 275, 908, 293], fill=INK)
    # Stuffed cheeks and a cookie halfway in.
    d.ellipse([735, 310, 830, 400], fill=(226, 205, 180), outline=INK, width=6)
    d.ellipse([885, 305, 980, 395], fill=(226, 205, 180), outline=INK, width=6)
    d.ellipse([828, 330, 888, 385], fill=CREAM, outline=INK, width=6)
    d.ellipse([842, 338, 872, 364], fill=INK)
    d.ellipse([790, 390, 845, 430], fill=COOKIE, outline=INK, width=6)
    for x, y in ((805, 402), (825, 412), (812, 420)):
        d.ellipse([x, y, x + 9, y + 9], fill=INK)
    # Little paws reaching into the bag the dog is holding.
    d.line([790, 430, 715, 445], fill=GREY, width=42)
    d.ellipse([685, 418, 740, 472], fill=GREY_DARK, outline=INK, width=6)
    d.line([820, 465, 740, 520], fill=GREY, width=42)
    d.ellipse([712, 495, 766, 548], fill=GREY_DARK, outline=INK, width=6)

    # Raccoon feet planted on the counter.
    d.ellipse([770, 468, 835, 505], fill=GREY_DARK, outline=INK, width=6)
    d.ellipse([865, 468, 930, 505], fill=GREY_DARK, outline=INK, width=6)
    for cx, cy, r in ((560, 455, 26), (620, 860, 34), (720, 905, 30),
                      (845, 855, 36)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COOKIE,
                  outline=INK, width=6)
        for dx, dy in ((-12, -8), (10, 4), (-2, 14)):
            d.ellipse([cx + dx, cy + dy, cx + dx + 10, cy + dy + 10], fill=INK)

    return img


def main() -> None:
    img = draw()
    assert img.size == (1024, 1024)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {os.path.getsize(path)} bytes, {img.size}")


if __name__ == "__main__":
    main()
