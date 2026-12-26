#!/usr/bin/env python3
"""Clean stickman renderer 59-65: hierarchy panel, 10s, 1080x1920."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W,H,FPS,DUR=1080,1920,30,10
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(s): return ImageFont.truetype(FONT,s)
EPISODES=[
(59,"uang-transport","Transport allowance approved!","Boss: Use it for the team trip first","I commute on hope now","$"),
(60,"lembur-terima-kasih","Overtime every single night","Manager: Payment? Our deepest thanks","Thanks don't pay rent","THX"),
(61,"bonus-presentasi","I did all the work","Senior presented it. Senior got the bonus","My name was in the footnotes","$"),
(62,"gaji-potongan","Salary finally increased!","New deductions unlocked","Take-home pay stayed home","$"),
(63,"pinjaman-kantor","Emergency loan fund opened","Boss: Leadership first, of course","My emergency can wait","$"),
(64,"uang-makan-dekorasi","Lunch money secured","Office decoration fund needs you","I eat next to the new plants","$"),
(65,"thr-cicilan","Holiday bonus is here!","Installments were already waiting","Bonus visited. Bills stayed.","$"),
]
ROLES=[("CEO",880,720,"#1f3a93"),("Boss",680,1020,"#c0392b"),("Manager",470,1320,"#e67e22"),("Worker",240,1620,"#8e44ad")]
def wrap(draw,text,f,maxw):
    words,lines,cur=text.split(),[],""
    for w in words:
        t=(cur+" "+w).strip()
        if draw.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur);cur=w
    if cur: lines.append(cur)
    return lines
def stick(d,x,y,color,scale=1.0,arm_up=False,sad=False,bob=0):
    y+=bob; r=int(52*scale)
    d.ellipse([x-r,y-r,x+r,y+r],fill="#f7d7a8",outline="black",width=6)
    ey=y-12
    d.ellipse([x-22,ey-8,x-10,ey+4],fill="black"); d.ellipse([x+10,ey-8,x+22,ey+4],fill="black")
    if sad: d.arc([x-24,y+8,x+24,y+44],180,360,fill="black",width=5)
    else: d.arc([x-24,y-2,x+24,y+34],0,180,fill="black",width=5)
    neck=y+r; hip=neck+int(150*scale)
    d.line([x,neck,x,hip],fill=color,width=int(26*scale))
    ay=neck+40
    if arm_up:
        d.line([x,ay,x-95,ay-85],fill="black",width=11); d.line([x,ay,x+95,ay-85],fill="black",width=11)
    else:
        d.line([x,ay,x-85,ay+80],fill="black",width=11); d.line([x,ay,x+85,ay+80],fill="black",width=11)
    d.line([x,hip,x-70,hip+170],fill="black",width=12); d.line([x,hip,x+70,hip+170],fill="black",width=12)
    return hip+170
def bubble(d,x,y,text,fill="white"):
    f=font(44); lines=wrap(d,text,f,560); lh=54; bw=max(d.textlength(l,font=f) for l in lines)+56; bh=lh*len(lines)+40
    x=max(30,min(x,W-bw-30)); y=max(210,min(y,H-bh-260))
    d.rounded_rectangle([x,y,x+bw,y+bh],radius=28,fill=fill,outline="black",width=5)
    for i,l in enumerate(lines): d.text((x+28,y+20+i*lh),l,font=f,fill="black")
def frame(ep,t):
    num,slug,hook,conflict,punch,prop=ep
    img=Image.new("RGB",(W,H),"#f3e2c2"); d=ImageDraw.Draw(img)
    # stairs
    for i in range(4):
        x0=120+i*210; y0=1620-i*300
        d.rectangle([x0,y0,x0+300,1720],fill="#d9b98a",outline="#8a6d3b",width=4)
    d.rectangle([0,1720,W,H],fill="#b08d5f")
    # banner hook always
    d.rectangle([0,0,W,190],fill="#141824")
    f=font(52); lines=wrap(d,hook.upper(),f,980)
    for i,l in enumerate(lines[:2]):
        tw=d.textlength(l,font=f); d.text(((W-tw)/2,28+i*64),l,font=f,fill="#ffd54a" if i else "white")
    phase=0 if t<3 else 1 if t<7 else 2
    for i,(role,x,base,color) in enumerate(ROLES):
        bob=int(math.sin(t*4+i)*6)
        sad=(phase==2 and role=="Worker")
        up=(phase==0 and role=="Worker") or (phase>=1 and role in("CEO","Boss"))
        feet=stick(d,x,base-372,color,1.0,up,sad,bob)
        tw=d.textlength(role,font=font(40)); d.text((x-tw/2,feet+14),role,font=font(40),fill="black")
    # money prop moves up hierarchy in phase1
    if phase>=1:
        px=430+int(min(1,(t-3)/2)*430); py=1180-int(min(1,(t-3)/2)*620)
        d.ellipse([px,py,px+110,py+110],fill="#2ecc71",outline="black",width=5)
        tw=d.textlength(prop,font=font(40)); d.text((px+55-tw/2,py+32),prop,font=font(40),fill="white")
    if phase==1: bubble(d,240,230,conflict,"#ffe9e9")
    if phase==2:
        bubble(d,60,860,punch,"#e8f6ff")
        f=font(46); txt="Follow for the next episode"
        tw=d.textlength(txt,font=f); d.rounded_rectangle([(W-tw)/2-30,1780,(W+tw)/2+30,1860],radius=24,fill="#141824")
        d.text(((W-tw)/2,1796),txt,font=f,fill="white")
    return img
def render(ep,outdir):
    num,slug=ep[0],ep[1]; name=f"stickman-{num}-{slug}-draf-qc.mp4"; out=os.path.join(outdir,name)
    raw=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
      "-f","lavfi","-i","sine=frequency=520:sample_rate=44100","-filter_complex","[1:a]volume=0.04,afade=t=in:st=0:d=0.5,afade=t=out:st=9.5:d=0.5[a]",
      "-map","0:v","-map","[a]","-t",str(DUR),"-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-c:a","aac","-shortest",out],stdin=subprocess.PIPE)
    for n in range(FPS*DUR):
        raw.stdin.write(frame(ep,n/FPS).tobytes())
    raw.stdin.close(); raw.wait()
    if raw.returncode or not os.path.getsize(out): raise SystemExit(f"render gagal {name}")
    print(name,os.path.getsize(out)); return name
if __name__=="__main__":
    outdir=sys.argv[1] if len(sys.argv)>1 else "out"; os.makedirs(outdir,exist_ok=True)
    only=[int(a) for a in sys.argv[2:]]
    for ep in EPISODES:
        if not only or ep[0] in only: render(ep,outdir)
