import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf"
def f(s): return ImageFont.truetype(F,s)
icon=Image.open("profile_icon_800_v2.png").convert("RGB").resize((430,430))
mask=Image.new("L",(430,430),0); ImageDraw.Draw(mask).ellipse((0,0,429,429),fill=255)
def grad(c1,c2):
    im=Image.new("RGB",(1280,670)); px=im.load()
    for y in range(670):
        for x in range(0,1280):
            t=(x/1280*0.6+y/670*0.4)
            px[x,y]=tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3))
    return im
def star(d,cx,cy,r,col):
    pts=[]
    for k in range(8):
        a=math.pi/4*k; rr=r if k%2==0 else r*0.28
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=col)
def make(out,c1,c2,accent,main,sub,seed):
    random.seed(seed)
    im=grad(c1,c2)
    glow=Image.new("RGBA",(1280,670),(0,0,0,0)); g=ImageDraw.Draw(glow)
    g.ellipse((40,90,580,630),fill=accent+(140,))
    glow=glow.filter(ImageFilter.GaussianBlur(40)); im.paste(glow,(0,0),glow)
    d=ImageDraw.Draw(im)
    def ok(x,y): return not (590<=x<=1240 and 160<=y<=570)
    for _ in range(140):
        x,y=random.randint(0,1279),random.randint(0,669); r=random.choice([2,2,3,4])
        if not ok(x,y): continue
        d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255) if random.random()<0.6 else accent)
    n=0
    while n<12:
        x,y=random.randint(560,1260),random.randint(20,650)
        if not ok(x,y) or (590<=x<=1240 and 130<=y<=600): continue
        n+=1
        star(d,x,y,random.randint(10,24),(255,255,255) if random.random()<0.5 else accent)
    d.ellipse((85,105,535,555),outline=accent,width=10)
    im.paste(icon,(95,115),mask)
    for (x,y,r) in [(120,130,34),(510,540,28),(520,150,20)]:
        star(d,x,y,r,accent)
    d.text((620,215),main,font=f(84),fill=(255,255,255),anchor="lm")
    d.text((620,315),"ありがとうございます！",font=f(60),fill=(255,255,255),anchor="lm")
    d.rounded_rectangle((615,385,1215,465),40,fill=accent)
    d.text((915,425),sub,font=f(36),fill=c1,anchor="mm")
    d.text((620,535),"23歳のAI実録｜ゼロからnote",font=f(30),fill=(255,255,255),anchor="lm")
    im.save(out)
GOLD=(240,196,90); PINK=(255,150,190); MINT=(120,230,210); LAV=(200,170,255); PEACH=(255,185,120)
make("thanks_follow1.png",(28,40,92),(70,40,120),GOLD,"フォロー","AIとnoteの記録を、週5本",1)
make("thanks_follow2.png",(60,30,100),(28,60,110),LAV,"フォロー","失敗も数字も、正直に",2)
make("thanks_suki1.png",(120,30,80),(60,30,110),PINK,"スキ","ほかの記事もよければどうぞ",3)
make("thanks_suki2.png",(20,70,90),(30,40,100),MINT,"スキ","次も、やったことだけを書きます",4)
make("thanks_suki3.png",(110,50,40),(70,30,90),PEACH,"スキ","数字も失敗も、そのまま記録",5)
print("ok")
