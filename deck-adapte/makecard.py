# Fabrique une carte Kiboo autour d'un dessin sur fond blanc.
# Ordre des calques : le dessin au fond, puis le cadre, puis la case et les numéros par-dessus.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageChops
src, color, num, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
W, H = 580, 880
font = lambda s: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", s)
T = 28                                             # épaisseur des traits
c = Image.new("RGBA", (W, H), "white")
# 1. le dessin, recadré sur le personnage puis centré dans la zone libre (au fond)
im = Image.open(src).convert("RGB")
bg = Image.new("RGB", im.size, "white")
box = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 24 else 0).getbbox()
im = im.crop(box)
im.thumbnail((400, 440), Image.LANCZOS)
c.paste(im, ((W - im.width) // 2, 160 + (440 - im.height) // 2))
# 2. le cadre en U sur un calque transparent (on efface le haut du rectangle)
f = Image.new("RGBA", (W, H), (0, 0, 0, 0)); df = ImageDraw.Draw(f)
df.rounded_rectangle((45, 120, 530, 835), 26, outline=color, width=T)
df.rectangle((0, 0, W, 152), fill=(0, 0, 0, 0))     # les barres commencent sous les numéros
df.rectangle((45 + T, 152, 530 - T, 152 + T), fill=(0, 0, 0, 0))
c.alpha_composite(f)
d = ImageDraw.Draw(c)
# 3. case du bas avec le grand numéro blanc
d.rounded_rectangle((100, 605, 475, 780), 26, fill=color)
d.text((288, 692), num, fill="white", font=font(130), anchor="mm")
# 4. barre du haut et numéros des coins, tout devant
d.rectangle((45, 0, 530, 150), fill="white")
d.rounded_rectangle((135 if len(num) == 1 else 150, 52, 445 if len(num) == 1 else 430, 78), 4, fill=color)
for x in (80, 498):
    d.text((x, 90), num, fill=color, font=font(120 if len(num) == 1 else 84), anchor="mm")
c = c.convert("RGB"); c.save(out)
c.resize((145, 220), Image.LANCZOS).save(out.replace(".png", "-petit.webp"), quality=90)
