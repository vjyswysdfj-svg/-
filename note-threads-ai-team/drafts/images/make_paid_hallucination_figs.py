from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf"
NAVY, TEAL, LG, WHITE, INK, RED = (30, 52, 96), (26, 154, 159), (236, 240, 245), (255, 255, 255), (40, 48, 60), (200, 70, 60)
def f(s): return ImageFont.truetype(F, s)
OUT = "/home/user/-/note-threads-ai-team/drafts/images/"

# 1. flow
W, H = 1280, 720
im = Image.new("RGB", (W, H), LG); d = ImageDraw.Draw(im)
d.text((W//2, 60), "前の私が、ハルシネーションを知るまで", font=f(42), fill=NAVY, anchor="mm")
steps = ["フォロワーの多い人の真似をして始めた",
         "AIの言うとおりに、そのまま投稿した",
         "なにも生まれず、有料プランのお金だけ飛んでいった",
         "「大丈夫」と言われたのに違った。ハルシネーションを知った",
         "今は、出す前に自分で確かめる"]
y = 120
for i, s in enumerate(steps):
    last = i == len(steps) - 1
    d.rounded_rectangle((140, y, 1140, y + 80), 16, fill=NAVY if last else WHITE, outline=NAVY, width=3)
    d.text((W//2, y + 40), s, font=f(32), fill=WHITE if last else INK, anchor="mm")
    if not last:
        d.polygon([(620, y + 88), (660, y + 88), (640, y + 112)], fill=TEAL)
    y += 118
im.save(OUT + "paid_hallucination_fig1_flow.png")

# 2. mistakes table
W, H = 1280, 960
im = Image.new("RGB", (W, H), LG); d = ImageDraw.Draw(im)
d.text((W//2, 55), "私が見た、AIの間違い7つ", font=f(42), fill=NAVY, anchor="mm")
cols = [(40, 230, "AI"), (230, 760, "何を間違えたか"), (760, 1240, "どう気づいたか")]
rows = [("ふわ（Muse）", "ない記事のタイトルを報告した", "noteの記事一覧を開いた"),
        ("ふわ（Muse）", "フォロワー数が私の画面とずれた", "自分のプロフィールを見た"),
        ("ふわ（Muse）", "タイトルを少し違う形で書いた", "1文字ずつ比べた"),
        ("Gemini", "字数を11個中5個まちがえた", "自分で数え直した"),
        ("Claude", "曜日を間違えた", "カレンダーで確かめた"),
        ("Claude", "「一致している」が見落としだった", "自分で並べて見比べた"),
        ("Claude", "私が言っていない気持ちを書いた", "下書きを自分で読んだ")]
y = 100; rh = 100
for x0, x1, t in cols:
    d.rectangle((x0, y, x1, y + 70), fill=NAVY, outline=WHITE, width=2)
    d.text(((x0 + x1)//2, y + 35), t, font=f(30), fill=WHITE, anchor="mm")
y += 70
for r in rows:
    for (x0, x1, _), t in zip(cols, r):
        d.rectangle((x0, y, x1, y + rh), fill=WHITE, outline=(190, 200, 210), width=2)
        d.text((x0 + 20, y + rh//2), t, font=f(28), fill=INK, anchor="lm")
    y += rh
im = im.crop((0, 0, W, y + 40)); im.save(OUT + "paid_hallucination_fig2_mistakes.png")

# 3. checklist
W, H = 1280, 820
im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
d.text((W//2, 70), "投稿前のチェック表", font=f(46), fill=WHITE, anchor="mm")
items = ["数字は、自分の画面で見た数と合っているか",
         "見た日付と時刻を、数字と一緒にメモしたか",
         "タイトルや名前は、元の画面と1文字ずつ合っているか",
         "日付・曜日・字数は、別の方法で確かめたか",
         "AIの「確かめた」「一致している」を、自分でも見比べたか",
         "気持ちや考えは、自分が言ったことか"]
y = 140
for s in items:
    d.rounded_rectangle((80, y, 1200, y + 90), 16, fill=WHITE)
    d.rectangle((115, y + 25, 155, y + 65), outline=NAVY, width=4)
    d.text((185, y + 45), s, font=f(32), fill=INK, anchor="lm")
    y += 105
d.text((W//2, y + 25), "AIに手伝ってもらった文章を、出す前に", font=f(28), fill=WHITE, anchor="mm")
im.save(OUT + "paid_hallucination_fig3_checklist.png")
print("ok")
