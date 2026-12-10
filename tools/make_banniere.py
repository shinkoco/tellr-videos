# Bannières YouTube TELLR (2560x1440) — logo officiel + slogan d'origine, tout ferré à gauche
import re, io, cairosvg
from PIL import Image, ImageDraw
import make_tellr as M
W,H=2560,1440
SX,SY,SW,SH=507,508,1546,423   # zone visible sur tous les appareils
OR,CR,INK='#EF4A23','#FFF6EC','#1A1A1A'
SRC=open('brand/lk_1_horizontal_FFF6EC.svg').read()
SRC=re.sub(r'<rect[^>]*/>','',SRC,count=1)
def lockup(width,icon,txt,hole):
    s=SRC.replace('fill="#EF4A23"','fill="@I"').replace('fill="#FFF6EC"','fill="@H"').replace('fill="#1A1A1A"','fill="@T"')
    s=s.replace('@I',icon).replace('@H',hole).replace('@T',txt)
    png=cairosvg.svg2png(bytestring=s.encode(),output_width=width*3)
    im=Image.open(io.BytesIO(png)).convert('RGBA'); im=im.crop(im.getbbox())
    return im.resize((width,int(im.height*width/im.width)),Image.LANCZOS)
def bub(img,x,y,w,h,fill): img.alpha_composite(M.bubble_img(w,h,fill),(x,y))
def quote(img,x,y,w,text,fill,col,size=48):
    d=ImageDraw.Draw(img); f=M.font('Black',size)
    lines=M.wrap(d,'« '+text+' »',f,w-110); lh=int(size*1.12)
    bh=int((60+len(lines)*lh+30)/0.76); bub(img,x,y,w,bh,fill)
    yy=y+56
    for l in lines: d.text((x+55,yy),l,font=f,fill=col); yy+=lh
def banner(bg,icon,txt,hole,s1,s2,qs,x=SX):
    im=Image.new('RGBA',(W,H),bg); d=ImageDraw.Draw(im)
    lk=lockup(640,icon,txt,hole)
    y=SY+4; im.alpha_composite(lk,(x,y)); y+=lk.height+40
    d.text((x+2,y),"Le live, raconté.",font=M.font('Black',84),fill=s1); y+=112
    d.text((x+2,y),"L'actu vue par les créateurs, en 90 sec.",font=M.font('Bold',44),fill=s2)
    for t,qx,qy,qw,sz in qs: quote(im,qx,qy,qw,t,qs_fill[bg],qs_col[bg],sz)
    return im
QA=[("Je suis en train de mourir.",1500,130,560,52),("C'est juste du papier toilette.",2090,850,440,46),("T'avais fait exprès de la casser.",60,1000,540,46)]
QC=[("T'avais fait exprès de la casser.",1500,110,520,46),("Je suis en train de mourir.",2065,520,470,44),("Il y a un souci : Alpha.",1560,1000,520,46),("C'est resté, c'est devenu le 30-11.",60,980,520,46),("T'as pas un livre d'économie à me citer ?",90,110,520,46)]
qs_fill={OR:INK,CR:OR,INK:OR}; qs_col={OR:CR,CR:CR,INK:CR}
def A(): return banner(OR,CR,CR,OR,CR,INK,QA)
def B(): return banner(CR,OR,INK,CR,INK,OR,QA)
def C(): return banner(INK,OR,CR,INK,CR,OR,QC)
if __name__=='__main__':
    out={}
    for n,fn in (('A',A),('B',B),('C',C)):
        im=fn(); im.convert('RGB').save(f'brand/youtube/tellr_banniere_{n}.png'); out[n]=im
    sheet=Image.new('RGB',(1280*3+40,720+560),(30,30,30))
    for i,(n,im) in enumerate(out.items()):
        p=im.convert('RGB').resize((1280,720)); d=ImageDraw.Draw(p)
        d.rectangle([SX/2,SY/2,(SX+SW)/2,(SY+SH)/2],outline=(255,255,0),width=3)
        sheet.paste(p,(i*1300,0))
        m=im.convert('RGB').crop((SX,SY,SX+SW,SY+SH)).resize((1280,int(1280*SH/SW))); sheet.paste(m,(i*1300,740))
    sheet.resize((sheet.width//2,sheet.height//2)).save('/tmp/ban/apercu.png')
