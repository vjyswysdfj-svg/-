from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf"
BG=(69,96,138); WHITE=(255,255,255); CREAM=(255,240,215)
icon=Image.open("profile_icon_800_v2.png").convert("RGB").resize((470,470))
mask=Image.new("L",(470,470),0); ImageDraw.Draw(mask).ellipse((0,0,469,469),fill=255)
def make(word,out):
    im=Image.new("RGB",(1280,670),BG); d=ImageDraw.Draw(im)
    d.ellipse((70,90,560,580),fill=CREAM)
    im.paste(icon,(80,100),mask)
    f=lambda s:ImageFont.truetype(F,s)
    d.text((630,230),word,font=f(96),fill=WHITE,anchor="lm")
    d.text((630,350),"ありがとうございます！",font=f(58),fill=WHITE,anchor="lm")
    d.line((630,430,1190,430),fill=CREAM,width=3)
    d.text((630,480),"23歳のAI実録｜ゼロからnote",font=f(34),fill=CREAM,anchor="lm")
    im.save(out)
make("フォロー","thanks_follow.png"); make("スキ","thanks_suki.png"); print("ok")
