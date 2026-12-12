from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf"
NAVY, TEAL, LG, WHITE, INK, GRAY, CORAL = (30,52,96),(26,154,159),(236,240,245),(255,255,255),(40,48,60),(150,160,175),(214,96,77)
def f(s): return ImageFont.truetype(F, s)
W, H = 1280, 760
im = Image.new("RGB", (W, H), LG); d = ImageDraw.Draw(im)
d.text((W//2, 55), "毎朝の表示の増え方（前の日の朝と比べて）", font=f(40), fill=NAVY, anchor="mm")
data = [("12/8朝", 206, "前日：記事あり"), ("12/9朝", 330, "前日：記事あり"), ("12/10朝", 184, "前日：記事なし"),
        ("12/11朝", -8, "前日：記事なし"), ("12/12朝", 65, "前日：記事2本")]
base = 520; scale = 330/360; x0, step, bw = 170, 220, 120
d.line((110, base, 1170, base), fill=GRAY, width=2)
for i, (lab, v, note) in enumerate(data):
    cx = x0 + i*step + bw//2; xl = x0 + i*step
    col = CORAL if v < 0 else TEAL
    h = max(abs(v)*scale, 6)
    if v >= 0:
        d.rounded_rectangle((xl, base-h, xl+bw, base), 6, fill=col)
        d.text((cx, base-h-28), f"+{v}", font=f(34), fill=INK, anchor="mm")
    else:
        d.rounded_rectangle((xl, base, xl+bw, base+h), 4, fill=col)
        d.text((cx, base+h+30), f"−{abs(v)}", font=f(34), fill=CORAL, anchor="mm")
    d.text((cx, 600), lab, font=f(30), fill=NAVY, anchor="mm")
    d.text((cx, 640), note, font=f(22), fill=INK, anchor="mm")
d.text((W//2, 715), "集計は「直近28日間」。記事を出さない日が続くと、古い日の分が外れて減ることがある", font=f(26), fill=NAVY, anchor="mm")
im.save("kyumu_fig1_daily.png"); print("ok")
