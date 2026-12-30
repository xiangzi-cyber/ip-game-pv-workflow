from PIL import Image, ImageDraw, ImageFont
import numpy as np, subprocess
import os; _F=os.environ.get("PV_FONTS","fonts"); ZC=os.path.join(_F,"ZCOOLKuaiLe-Regular.ttf"); BA=os.path.join(_F,"Baloo2-ExtraBold.ttf")
INK=(45,27,78); PUR=(130,56,200); DOT=(146,76,214); YEL=(255,210,63); ORA=(255,133,0); CREAM=(255,247,230); WHITE=(255,255,255); DEEP=(90,24,154)
W,H=1920,1080; FPS=30
def font(p,s): return ImageFont.truetype(p,s)
def bg():
    im=Image.new("RGB",(W,H),PUR); d=ImageDraw.Draw(im)
    for y in range(30,H,60):
        for x in range(30,W,60): d.ellipse((x-4,y-4,x+4,y+4),fill=DOT)
    return im
def back(t,c=1.56):  # easeOutBack
    t=max(0.0,min(1.0,t)); c3=c+1; return 1+c3*(t-1)**3+c*(t-1)**2
def prog(t,a,dur): return (t-a)/dur
def paste_scaled(canvas,layer,cx,cy,scale,alpha=1.0):
    if scale<=0.01 or alpha<=0.01: return
    w,h=layer.size; L=layer.resize((max(1,int(w*scale)),max(1,int(h*scale))),Image.LANCZOS)
    if alpha<1:
        a=L.getchannel("A").point(lambda v:int(v*alpha)); L.putalpha(a)
    canvas.alpha_composite(L,(int(cx-L.width/2),int(cy-L.height/2)))
def sticker_text(s,size,fill,fp=ZC,stroke=8,shadow=8):
    f=font(fp,size); tmp=ImageDraw.Draw(Image.new("RGBA",(1,1)))
    b=tmp.textbbox((0,0),s,font=f,stroke_width=stroke)
    w,h=b[2]-b[0]+shadow+4,b[3]-b[1]+shadow+4
    L=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.text((-b[0]+shadow,-b[1]+shadow),s,font=f,fill=INK,stroke_width=stroke,stroke_fill=INK)
    d.text((-b[0],-b[1]),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=INK)
    return L
def panel(w,h,fill=WHITE,r=36,border=6,shadow=10):
    L=Image.new("RGBA",(w+shadow,h+shadow),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((shadow,shadow,w+shadow-1,h+shadow-1),radius=r,fill=INK)
    d.rounded_rectangle((0,0,w-1,h-1),radius=r,fill=fill,outline=INK,width=border)
    return L
def card_layer(path,height):
    c=Image.open(path).convert("RGBA"); s=height/c.height; c=c.resize((int(c.width*s),height),Image.LANCZOS)
    m=Image.new("L",c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.width-1,c.height-1),radius=28,fill=255); c.putalpha(m)
    L=Image.new("RGBA",(c.width+22,c.height+22),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((12,12,c.width+21,c.height+21),radius=34,fill=INK)
    d.rounded_rectangle((0,0,c.width+9,c.height+9),radius=34,fill=INK)
    L.alpha_composite(c,(5,5)); return L
def render(path,dur,frame_fn):
    n=int(round(dur*FPS))
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",path],stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame_fn(i/FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait()
