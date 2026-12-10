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
def banner(bg,icon,txt,hole,s1,s2,x=SX):
    im=Image.new('RGBA',(W,H),bg); d=ImageDraw.Draw(im)
    lk=lockup(640,icon,txt,hole)
    y=SY+4; im.alpha_composite(lk,(x,y)); y+=lk.height+40
    d.text((x+2,y),"Le live, raconté.",font=M.font('Black',84),fill=s1); y+=112
    d.text((x+2,y),"L'actu vue par les créateurs, en 90 sec.",font=M.font('Bold',44),fill=s2)
    return im
def A(): return banner(OR,CR,CR,OR,CR,INK)
def B(): return banner(CR,OR,INK,CR,INK,OR)
def C(): return banner(INK,OR,CR,INK,CR,OR)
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
