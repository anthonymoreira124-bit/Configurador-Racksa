# Utilidades comunes para los 3 reels de tendencias (2026-12-05). PIL + ffmpeg, 1080x1920, 30 fps.
import os, sys, math, random, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/mnt/project-files/racksa_proyecto/'
sys.path.insert(0,R+'publicidad/pie_racksa')
from pie_racksa import mapa
BANCO=R+'publicidad/banco/'
W,H,FPS=1080,1920,30
NAVY=(8,42,92); BLUE=(15,76,157); GOLD=(250,199,12); RED=(225,70,42); WHITE=(255,255,255); SOFT=(215,225,240)
FD=R+'logo/navidad/recursos/'
A=lambda s:ImageFont.truetype(FD+'Anton.ttf',int(s))
B=lambda s:ImageFont.truetype(FD+'Poppins-Bold.ttf',int(s))
M=lambda s:ImageFont.truetype(FD+'Poppins-600.ttf',int(s))
LOGOC=Image.open(R+'logo/navidad/RACKSA_LOGO_NAVIDAD_OFICIAL_circular.png').convert('RGBA')
CIERRE=Image.open(R+'publicidad/redes/plantillas/cierre_video_con_web.jpg').convert('RGB').resize((W,H))
_cd=ImageDraw.Draw(CIERRE); _cd.rectangle([0,0,W,1075],fill=WHITE)
_lg=LOGOC.resize((900,900),Image.LANCZOS); CIERRE.paste(_lg,((W-900)//2,150),_lg)
MAPA=mapa(300,(-81.2,-75.1,-5.1,1.5),fill=GOLD,borde=NAVY,lw=2)

def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def eio(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def back(x):
    x=max(0,min(1,x)); c=1.70158; return 1+(c+1)*(x-1)**3+c*(x-1)**2

def foto(path,ancho=W,alto=H,cx=0.5,cy=0.5,margen=1.12):
    """Recorta la foto a 9:16 con margen para el push-in; nitidez suave, sin cambiar contenido."""
    im=Image.open(path).convert('RGB'); w,h=im.size
    tw,th=int(ancho*margen),int(alto*margen); s=max(tw/w,th/h)
    im=im.resize((int(w*s+1),int(h*s+1)),Image.LANCZOS); w,h=im.size
    x0=int((w-tw)*cx); y0=int((h-th)*cy)
    im=im.crop((x0,y0,x0+tw,y0+th))
    return im.filter(ImageFilter.UnsharpMask(2,60,2))

def push(im,p,z0=1.0,z1=1.08,dx=0,dy=0):
    """Empujón lento de cámara: ventana = tamaño/zoom, desplazamiento dx,dy en [-1,1]."""
    w,h=im.size; z=z0+(z1-z0)*p
    vw=w/z; vh=vw*H/W
    if vh>h: vh=h; vw=vh*W/H
    x0=(w-vw)/2*(1+dx*p); y0=(h-vh)/2*(1+dy*p)
    return im.resize((W,H),Image.BICUBIC,box=(x0,y0,x0+vw,y0+vh))

def grad_bottom(y0=1050,alpha=215):
    g=np.zeros((H,W,4),np.uint8); y=np.arange(H)
    g[...,3]=(np.clip((y-y0)/(H-y0),0,1)**1.4*alpha)[:,None].astype(np.uint8)
    return Image.fromarray(g,'RGBA')
def grad_top(y1=520,alpha=170):
    g=np.zeros((H,W,4),np.uint8); y=np.arange(H)
    g[...,3]=(np.clip((y1-y)/y1,0,1)**1.6*alpha)[:,None].astype(np.uint8)
    return Image.fromarray(g,'RGBA')
def veil(alpha):
    return Image.new('RGBA',(W,H),(0,0,0,int(alpha)))

def texto_sombra(img,xy,s,font,fill=WHITE,anchor='la',sombra=150,blur=8,off=(0,4)):
    """Texto con sombra difusa (estilo nativo de reels)."""
    lay=Image.new('RGBA',img.size,(0,0,0,0)); d=DD(lay)
    d.text((xy[0]+off[0],xy[1]+off[1]),s,font=font,fill=(0,0,0,sombra),anchor=anchor)
    lay=lay.filter(ImageFilter.GaussianBlur(blur)); img.alpha_composite(lay)
    DD(img).text(xy,s,font=font,fill=fill,anchor=anchor)

def mascara(img,xy,s,font,fill,p,anchor='la'):
    """Máscara de texto: la línea sube desde detrás de un borde."""
    if p<=0: return
    d0=DD(img); bb=d0.textbbox((0,0),s,font=font,anchor=anchor)
    tw,th=bb[2]-bb[0]+20,bb[3]-bb[1]+30
    lay=Image.new('RGBA',(tw,th),(0,0,0,0)); DD(lay).text((10-bb[0],10-bb[1]+int(th*(1-ease(p)))),s,font=font,fill=fill,anchor=anchor)
    img.alpha_composite(lay,(int(xy[0]+bb[0]-10),int(xy[1]+bb[1]-10)))

class Salida:
    def __init__(s,out):
        s.p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
            '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
        s.n=0
    def put(s,im): s.p.stdin.write(im.convert('RGB').tobytes()); s.n+=1
    def close(s): s.p.stdin.close(); s.p.wait()

def cierre(sal,last,dur=3.6):
    n=int(dur*FPS)
    for i in range(n):
        tt=i/FPS
        im=CIERRE if tt>0.4 else Image.blend(last.convert('RGB'),CIERRE,tt/0.4)
        sal.put(im)

def clip(path,ss,dur,speed=1.0,eq=True):
    n=int(round(dur*FPS))
    vf=(f"setpts=PTS/{speed},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}")
    if eq: vf+=",eq=contrast=1.05:saturation=1.10,unsharp=5:5:0.5"
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',path,'-t',str(dur*speed+0.4),'-vf',vf,
        '-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fr=[Image.frombuffer('RGB',(W,H),raw[i*W*H*3:(i+1)*W*H*3]) for i in range(len(raw)//(W*H*3))]
    while len(fr)<n: fr.append(fr[-1])
    return fr[:n]

class DD:
    """Dibujo con mezcla alfa real sobre imágenes RGBA (cada trazo se compone encima)."""
    def __init__(s,img): s.img=img
    def _do(s,fn,*a,**k):
        if s.img.mode!='RGBA': return getattr(ImageDraw.Draw(s.img),fn)(*a,**k)
        lay=Image.new('RGBA',s.img.size,(0,0,0,0)); getattr(ImageDraw.Draw(lay),fn)(*a,**k); s.img.alpha_composite(lay)
    def text(s,*a,**k): s._do('text',*a,**k)
    def rectangle(s,*a,**k): s._do('rectangle',*a,**k)
    def rounded_rectangle(s,*a,**k): s._do('rounded_rectangle',*a,**k)
    def polygon(s,*a,**k): s._do('polygon',*a,**k)
    def line(s,*a,**k): s._do('line',*a,**k)
    def ellipse(s,*a,**k): s._do('ellipse',*a,**k)
    def textbbox(s,*a,**k): return ImageDraw.Draw(s.img).textbbox(*a,**k)
