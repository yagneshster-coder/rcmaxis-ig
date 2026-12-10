
# Reel renderer v2 (10 Dec 2026): same RCMAXIS look, plus a visual change on every beat
# (alternating background, slow zoom, EOB mock-up panel), payoff card, hook visible at 1.0 s for the cover.
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
FD=os.environ.get("FONTS","/mnt/files/rcm/fonts"); FFMPEG=os.environ.get("FFMPEG","ffmpeg")
def F(w,s): return ImageFont.truetype(f"{FD}/m{w}.ttf",s)
NAVY=(11,30,58); NAVY2=(18,46,88); BLUE=(47,127,240); LB=(95,163,255); WHITE=(255,255,255); TRK=(20,48,84); DARK="0x101010"
W,H=1080,1920
def wrap(d,t,f,mw):
    out=[]
    for para in t.split("\n"):
        cur=""
        for w in para.split(" "):
            x=(cur+" "+w).strip()
            if d.textlength(x,font=f)<=mw: cur=x
            else: out.append(cur); cur=w
        out.append(cur)
    return out
def ctext(d,y,t,f,fill,lh):
    for ln in t: d.text(((W-d.textlength(ln,font=f))/2,y),ln,font=f,fill=fill); y+=lh
    return y
def base(prog,bg=NAVY):
    onblue=bg==BLUE; acc=NAVY if onblue else BLUE; trk=(30,90,190) if onblue else TRK; bar=WHITE if onblue else LB
    im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im); f=F(800,46)
    a,b,c="RCM","A","XIS"; x=(W-d.textlength(a+b+c,font=f))/2
    for s,col in ((a,WHITE),(b,acc),(c,WHITE)): d.text((x,118),s,font=f,fill=col); x+=d.textlength(s,font=f)
    d.rounded_rectangle((90,1640,990,1652),radius=6,fill=trk)
    if prog>0: d.rounded_rectangle((90,1640,90+int(900*prog),1652),radius=6,fill=bar)
    fo=F(700,40); t="Follow @rcm.axis"; d.text(((W-d.textlength(t,font=fo))/2,1712),t,font=fo,fill=WHITE if onblue else LB)
    return im,d
def title_card(kicker,title):
    im,d=base(0.0); fk=F(800,34); tw=d.textlength(kicker,font=fk)
    d.rounded_rectangle(((W-tw)/2-36,560,(W+tw)/2+36,640),radius=40,fill=BLUE); d.text(((W-tw)/2,579),kicker,font=fk,fill=WHITE)
    ft=F(800,84); ctext(d,720,wrap(d,title,ft,880),ft,WHITE,110); return im
def card(head,body,prog,alt):
    im,d=base(prog,NAVY2 if alt else NAVY); fh=F(800,74); fb=F(500,48)
    hl=wrap(d,head,fh,880); bl=wrap(d,body,fb,840); hgt=len(hl)*96+40+len(bl)*66; y=920-hgt//2
    y=ctext(d,y,hl,fh,LB,96); d.rounded_rectangle((W/2-70,y+4,W/2+70,y+14),radius=5,fill=BLUE)
    ctext(d,y+40,bl,fb,WHITE,66); return im
def eob_card(rows,prog):
    im,d=base(prog); d.rounded_rectangle((110,560,970,1300),radius=28,fill=WHITE)
    fh=F(800,44); d.text((160,610),"EXPLANATION OF BENEFITS",font=fh,fill=NAVY)
    d.rectangle((160,680,920,686),fill=BLUE); fr=F(700,46); y=730
    for r in rows:
        lab,val=r.rsplit(" ",1)
        d.text((160,y),lab,font=fr,fill=NAVY); d.text((920-d.textlength(val,font=fr),y),val,font=fr,fill=BLUE); y+=105
    return im
def payoff_card(text):
    im,d=base(1.0,BLUE); fk=F(800,34); k="THE TAKEAWAY"; tw=d.textlength(k,font=fk)
    d.rounded_rectangle(((W-tw)/2-36,620,(W+tw)/2+36,700),radius=40,fill=NAVY); d.text(((W-tw)/2,639),k,font=fk,fill=WHITE)
    ft=F(800,70); ctext(d,780,wrap(d,text,ft,860),ft,WHITE,96); return im
def end_card():
    im,d=base(1.0); ft=F(800,82); ctext(d,800,["Follow","@rcm.axis"],ft,WHITE,108)
    fb=F(500,46); ctext(d,1040,["US RCM careers, explained daily"],fb,(225,232,245),60); return im
def seg(im,dur,path,zoom):
    png=path.replace(".mp4",".png"); im.save(png); fr=int(round(dur*30))
    z=f"zoompan=z='1+0.035*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30," if zoom else ""
    vf=f"{z}fade=t=in:st=0:d=0.3:color={DARK},fade=t=out:st={dur-0.3:.2f}:d=0.3:color={DARK},format=yuv420p"
    inp=["-i",png] if zoom else ["-loop","1","-framerate","30","-t",f"{dur}","-i",png]
    subprocess.run([FFMPEG,"-v","error","-y","-threads","1"]+inp+["-vf",vf,"-frames:v",str(fr),"-c:v","libx264","-preset","veryfast","-crf","20","-r","30",path],check=True)
def build(out,kicker,hook,beats,payoff,audio,tmp):
    os.makedirs(tmp,exist_ok=True); n=len(beats)+1; frames=[(title_card(kicker,hook),2.4,False)]
    for i,b in enumerate(beats):
        p=(i+1)/n
        if b[0]=="EOB": frames.append((eob_card(b[1],p),3.6,True)); continue
        h,body=b; dur=3.4 if "Pause and answer" in body else (2.2 if h=="Answer" else 2.7)
        frames.append((card(h,body,p,i%2==1),dur,True))
    frames+=[(payoff_card(payoff),3.0,True),(end_card(),2.2,False)]
    parts=[]
    for i,(im,dur,z) in enumerate(frames):
        mp=f"{tmp}/p{i}.mp4"; seg(im,dur,mp,z); parts.append(mp)
    lst=f"{tmp}/list.txt"; open(lst,"w").write("".join(f"file '{p}'\n" for p in parts)); total=sum(f[1] for f in frames)
    subprocess.run([FFMPEG,"-v","error","-y","-f","concat","-safe","0","-i",lst,"-stream_loop","-1","-i",audio,
        "-filter_complex",f"[1:a]atrim=0:{total},afade=t=out:st={total-1.5:.2f}:d=1.5[a]","-map","0:v","-map","[a]",
        "-c:v","copy","-c:a","aac","-b:a","160k","-t",f"{total}","-movflags","+faststart",out],check=True)
    return total
