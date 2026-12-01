from PIL import Image, ImageDraw, ImageFont
import os
D="/home/user/ig"
def f(w,s): return ImageFont.truetype(f"{D}/fonts/m{w}.woff",s)
NAVY="#0B1F3A"; BLUE="#2F7FF0"; LB="#5FA3FF"; WHITE="#FFFFFF"; BG="#F4F7FB"; GREY="#5B6B82"; INK="#0B1F3A"; GHOST="#12305A"
W,H=1080,1350; M=96
OUT=f"{D}/jan_out"; os.makedirs(OUT,exist_ok=True)
def wrap(d,text,font,maxw):
    lines=[]
    for para in text.split("\n"):
        cur=""
        for w in para.split(" "):
            t=(cur+" "+w).strip()
            if d.textlength(t,font=font)<=maxw: cur=t
            else: lines.append(cur); cur=w
        lines.append(cur)
    return lines
def block(d,xy,text,font,fill,maxw,lh=1.25):
    x,y=xy
    for ln in wrap(d,text,font,maxw):
        d.text((x,y),ln,font=font,fill=fill); y+=int(font.size*lh)
    return y
def chevron(d,x,y,s,col):
    pts=[(0,0),(35,-72.8),(70,0),(47.65,0),(35,-26.32),(22.35,0)]
    d.polygon([(x+px*s/70,y+py*s/70) for px,py in pts],fill=col)
def canvas(dark=True):
    im=Image.new("RGB",(W,H),NAVY if dark else BG); return im,ImageDraw.Draw(im)
def kicker(d,y,t,dark=True):
    fo=f(800,30); tw=d.textlength(t,font=fo)
    d.rounded_rectangle((M,y,M+tw+42,y+56),radius=28,fill=BLUE)
    d.text((M+21,y+12),t,font=fo,fill=WHITE)
def footer(d,dark=True,page=None):
    chevron(d,M,H-80,30,LB if dark else BLUE)
    d.text((M+44,H-92),"RCMAXIS",font=f(800,32),fill=WHITE if dark else INK)
    if page:
        d.text((W//2-70,H-92),"@rcm.axis",font=f(500,28),fill=LB if dark else BLUE)
        d.text((W-M-40,H-92),page,font=f(500,28),fill=LB if dark else BLUE)
    else:
        tw=d.textlength("@rcm.axis",font=f(500,28)); d.text((W-M-tw,H-92),"@rcm.axis",font=f(500,28),fill=LB if dark else BLUE)
def list_single(name,k,title,items,note=None):
    im,d=canvas(True); kicker(d,150,k)
    y=block(d,(M,240),title,f(800,62),WHITE,W-2*M,1.15)+50
    for a,b in items:
        n=len(wrap(d,b,f(500,34),W-2*M-72)); hh=110+n*42
        d.rounded_rectangle((M,y,W-M,y+hh),radius=22,fill=GHOST)
        d.text((M+36,y+28),a,font=f(800,42),fill=LB)
        block(d,(M+36,y+88),b,f(500,34),WHITE,W-2*M-72,1.2)
        y+=hh+22
    if note: block(d,(M,y+24),note,f(700,36),WHITE,W-2*M,1.3)
    footer(d); im.save(f"{OUT}/{name}.jpg",quality=95)
def _cover(name,k,title,sub,page):
    im,d=canvas(True); chevron(d,W-M-300,H-150,360,GHOST)
    kicker(d,200,k); y=block(d,(M,310),title,f(800,84),WHITE,W-2*M,1.12)+30
    block(d,(M,y),sub,f(500,40),LB,W-2*M-100,1.3)
    d.text((M,H-220),"Swipe",font=f(800,36),fill=WHITE)
    d.line((M+125,H-198,M+185,H-198),fill=WHITE,width=5); d.polygon([(M+185,H-210),(M+205,H-198),(M+185,H-186)],fill=WHITE)
    footer(d,True,page); im.save(f"{OUT}/{name}.jpg",quality=95)
def _bullets(name,title,items,page,top=260):
    im,d=canvas(False)
    y=block(d,(M,top),title,f(800,66),INK,W-2*M,1.15)+80
    for t in items:
        chevron(d,M,y+46,34,BLUE)
        y=block(d,(M+64,y),t,f(500,46),INK,W-2*M-64,1.35)+50
    footer(d,False,page); im.save(f"{OUT}/{name}.jpg",quality=95)
def _endcard(name,title,sub,page):
    im,d=canvas(True); chevron(d,W//2-120,560,240,BLUE)
    y=block(d,(M,640),title,f(800,62),WHITE,W-2*M,1.15)+40
    block(d,(M,y),sub,f(500,38),LB,W-2*M,1.35)
    footer(d,True,page); im.save(f"{OUT}/{name}.jpg",quality=95)
def cover(name,k,title,sub,i,n): _cover(name,k,title,sub,f"{i}/{n}")
def bullets(name,title,items,i,n): _bullets(name,title,items,f"{i}/{n}")
def cta(name,title,sub,i,n): _endcard(name,title,sub,f"{i}/{n}")
def code(name,c,title,move,i,n):
    im,d=canvas(False); sz=170
    while d.textlength(c,font=f(800,sz))>W-2*M: sz-=10
    d.text((M,220+(170-sz)),c,font=f(800,sz),fill=BLUE)
    y=block(d,(M,460),title,f(700,58),INK,W-2*M,1.2)+50
    d.rounded_rectangle((M,y,W-M,y+400),radius=24,fill=WHITE,outline="#D9E3F0",width=3)
    d.text((M+42,y+40),"NEXT MOVE",font=f(800,28),fill=BLUE)
    block(d,(M+42,y+100),move,f(500,42),INK,W-2*M-84,1.4)
    footer(d,False,f"{i}/{n}"); im.save(f"{OUT}/{name}.jpg",quality=95)
def steps(name,title,items,i,n):
    im,d=canvas(False)
    y=block(d,(M,190),title,f(800,66),INK,W-2*M,1.15)+70
    for num,t,desc in items:
        d.ellipse((M,y,M+92,y+92),fill=BLUE)
        tw=d.textlength(str(num),font=f(800,44)); d.text((M+46-tw/2,y+20),str(num),font=f(800,44),fill=WHITE)
        d.text((M+136,y+2),t,font=f(700,46),fill=INK)
        y=block(d,(M+136,y+66),desc,f(500,36),GREY,W-2*M-136,1.35)+70
    footer(d,False,f"{i}/{n}"); im.save(f"{OUT}/{name}.jpg",quality=95)
def cards(name,k,title,items,foot=None):
    im,d=canvas(False); kicker(d,140,k)
    y=block(d,(M,240),title,f(800,66),INK,W-2*M,1.15)+40
    for t,desc in items:
        nl=len(wrap(d,desc,f(500,34),W-2*M-80)); hh=120+nl*44
        d.rounded_rectangle((M,y,W-M,y+hh),radius=22,fill=WHITE,outline="#D9E3F0",width=3)
        d.text((M+40,y+30),t,font=f(800,42),fill=BLUE)
        block(d,(M+40,y+92),desc,f(500,34),INK,W-2*M-80,1.3)
        y+=hh+30
    if foot: block(d,(M,y+20),foot,f(800,38),INK,W-2*M,1.3)
    footer(d,False); im.save(f"{OUT}/{name}.jpg",quality=95)
def single(name,k,title,body,dark=False,src=None,big=None):
    im,d=canvas(dark); c=WHITE if dark else INK; g=LB if dark else GREY
    if dark: chevron(d,W-M-240,H-150,280,GHOST)
    kicker(d,200,k); y=330
    if big:
        d.text((M,y),big,font=f(800,190),fill=LB if dark else BLUE); y+=250
    y=block(d,(M,y),title,f(800,80 if not big else 56),c,W-2*M,1.12)+60
    block(d,(M,y),body,f(500,44),g,W-2*M-(80 if dark else 0),1.45)
    if src: d.text((M,H-160),src,font=f(400,24),fill=GREY)
    footer(d,dark); im.save(f"{OUT}/{name}.jpg",quality=95)
