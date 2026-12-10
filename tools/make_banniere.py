import sys; sys.path.insert(0,'/home/claude/tellr-videos/tools')
import make_tellr as M
from PIL import Image, ImageDraw
W,H=2560,1440
SX,SY,SW,SH=507,508,1546,423   # zone visible sur tous les appareils
OR,CR,INK=M.OR,M.CR,M.INKH
def rgb(h): return h
def bub(img,x,y,w,h,fill,flip=False):
    b=M.bubble_img(w,h,fill)
    img.alpha_composite(b,(x,y))
def quote(img,x,y,w,text,fill,col,size=64,who=None):
    d=ImageDraw.Draw(img); f=M.font('Black',size)
    lines=M.wrap(d,'« '+text+' »',f,w-110); lh=int(size*1.12)
    bh=int((60+len(lines)*lh+(60 if who else 30))/0.76)
    bub(img,x,y,w,bh,fill)
    yy=y+56
    if who:
        d.text((x+55,yy),who.upper(),font=M.font('Bold',30),fill=INK if fill==OR else CR); yy+=52
    for l in lines: d.text((x+55,yy),l,font=f,fill=col); yy+=lh
    return bh
def A():  # fond orange, logo crème ferré à gauche, bulles sur les côtés
    im=Image.new('RGBA',(W,H),OR); d=ImageDraw.Draw(im)
    wm=M.wordmark_img(560,CR); im.alpha_composite(wm,(SX,SY+10))
    y=SY+10+wm.height+34
    d.text((SX+4,y),"Le live, raconté.",font=M.font('Black',76),fill=CR)
    d.text((SX+4,y+100),"Les meilleurs moments des lives et de YouTube, chaque jour.",font=M.font('Medium',36),fill=INK)
    quote(im,1500,130,560,"Je suis en train de mourir.",INK,CR,52)
    quote(im,2090,850,440,"C'est juste du papier toilette.",INK,CR,46)
    quote(im,60,1000,540,"T'avais fait exprès de la casser.",INK,CR,46)
    return im
def B():  # fond crème, grande bulle orange (marque) à gauche
    im=Image.new('RGBA',(W,H),CR); d=ImageDraw.Draw(im)
    bub(im,SX-30,SY-20,620,400,OR)
    wm=M.wordmark_img(440,CR); im.alpha_composite(wm,(SX+50,SY+40))
    d.text((SX+54,SY+40+wm.height+24),"Le live, raconté.",font=M.font('Black',44),fill=CR)
    x=SX+660
    d.text((x,SY+30),"Chaque jour,",font=M.font('Black',64),fill=INK)
    d.text((x,SY+112),"les meilleurs moments",font=M.font('Black',64),fill=INK)
    d.text((x,SY+194),"des lives et de YouTube.",font=M.font('Black',64),fill=OR)
    quote(im,1500,120,560,"Je suis en train de mourir.",OR,CR,50)
    quote(im,2090,900,440,"C'est juste du papier toilette.",OR,CR,44)
    quote(im,60,980,540,"T'avais fait exprès de la casser.",OR,CR,44)
    return im
def C():  # fond noir, logo orange, bulles orange comme la grille TikTok
    im=Image.new('RGBA',(W,H),INK); d=ImageDraw.Draw(im)
    wm=M.wordmark_img(560,OR); im.alpha_composite(wm,(SX,SY+10))
    y=SY+10+wm.height+34
    d.text((SX+4,y),"Le live, raconté.",font=M.font('Black',76),fill=CR)
    d.text((SX+4,y+100),"Clash · anecdotes · réactions",font=M.font('Bold',40),fill=OR)
    for t,x,y in (("T'avais fait exprès de la casser.",1500,110),("Je suis en train de mourir.",2090,520),("Il y a un souci : Alpha.",1560,1000),("C'est resté, c'est devenu le 30-11.",60,980),("T'as pas un livre d'économie à me citer ?",90,110)):
        quote(im,x,y,520,t,OR,CR,46)
    return im
outs={}
for n,fn in (('A',A),('B',B),('C',C)):
    im=fn(); im.convert('RGB').save(f'/tmp/ban/tellr_banniere_{n}.png'); outs[n]=im
# aperçu avec la zone de sécurité (pointillés) + simulation mobile
sheet=Image.new('RGB',(1280*3+40,720+560),(30,30,30))
for i,(n,im) in enumerate(outs.items()):
    p=im.convert('RGB').resize((1280,720)); d=ImageDraw.Draw(p)
    d.rectangle([SX/2,SY/2,(SX+SW)/2,(SY+SH)/2],outline=(255,255,0),width=3)
    sheet.paste(p,(i*1300,0))
    m=im.convert('RGB').crop((SX,SY,SX+SW,SY+SH)).resize((1280,int(1280*SH/SW))); sheet.paste(m,(i*1300,740))
sheet.resize((sheet.width//2,sheet.height//2)).save('/tmp/ban/apercu.png')
