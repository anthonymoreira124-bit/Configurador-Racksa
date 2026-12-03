# Reel «Ficha de obra» — proyectos reales Racksa Ecuador. 1080x1920, 30 fps. PIL + ffmpeg.
# Uso: python render.py [salida.mp4] [t_preview]
import os, sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0,'/mnt/project-files/racksa_proyecto/publicidad/pie_racksa')
from pie_racksa import mapa
R='/mnt/project-files/racksa_proyecto/'; HERE=os.path.dirname(os.path.abspath(__file__))
CR=R+'publicidad/videos/crudos/videos/video_%s.mp4'
W,H,FPS=1080,1920,30
NAVY=(8,42,92); GOLD=(250,199,12); WHITE=(255,255,255); SOFT=(215,225,240)
FD=R+'logo/navidad/recursos/'
A=lambda s:ImageFont.truetype(FD+'Anton.ttf',s)
B=lambda s:ImageFont.truetype(FD+'Poppins-Bold.ttf',s)
M=lambda s:ImageFont.truetype(FD+'Poppins-600.ttf',s)
LOGOC=Image.open(R+'logo/navidad/RACKSA_LOGO_NAVIDAD_OFICIAL_circular.png').convert('RGBA')
CIERRE=Image.open(R+'publicidad/redes/plantillas/cierre_video_con_web.jpg').convert('RGB')
cd=ImageDraw.Draw(CIERRE); cd.rectangle([0,0,W,1075],fill=WHITE)
_lg=LOGOC.resize((900,900),Image.LANCZOS); CIERRE.paste(_lg,((W-900)//2,150),_lg)

def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def eio(x): x=max(0,min(1,x)); return x*x*(3-2*x)

# ---------- clips
def load(clip,ss,dur,speed=1.0):
    n=int(round(dur*FPS))
    vf=(f"setpts=PTS/{speed},fps={FPS},crop=904:1608:(iw-904)/2:0,scale={W}:{H}:flags=lanczos,"
        "eq=contrast=1.06:saturation=1.12:brightness=0.01,unsharp=5:5:0.5")
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',CR%clip,'-t',str(dur*speed+0.3),'-vf',vf,
        '-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fr=[Image.frombuffer('RGB',(W,H),raw[i*W*H*3:(i+1)*W*H*3]) for i in range(len(raw)//(W*H*3))]
    while len(fr)<n: fr.append(fr[-1])
    return fr[:n]

def zoom(im,z):
    if z<=1.001: return im
    cw,ch=W/z,H/z; x0,y0=(W-cw)/2,(H-ch)/2
    return im.resize((W,H),Image.BICUBIC,box=(x0,y0,x0+cw,y0+ch))

GRAD=Image.new('RGBA',(W,H),(0,0,0,0))
_g=np.zeros((H,W,4),np.uint8); y=np.arange(H)
a=np.clip((y-1050)/(1920-1050),0,1)**1.4*215; _g[...,3]=a[:,None].astype(np.uint8)
GRAD=Image.fromarray(_g,'RGBA')
_t=np.zeros((H,W,4),np.uint8); a2=np.clip((520-y)/520,0,1)**1.6*170; _t[...,3]=a2[:,None].astype(np.uint8)
TOPG=Image.fromarray(_t,'RGBA')

def type_text(d,xy,s,font,fill,p):
    k=int(len(s)*max(0,min(1,p)))
    if k>0: d.text(xy,s[:k],font=font,fill=fill)

# ---------- ficha de obra (abajo izquierda)
X0=70; YF=1265
def ficha(img,tt,num,titulo,sub,filas,etapas=None,etapa=-1,etapa_t=0):
    img.alpha_composite(GRAD)
    d=ImageDraw.Draw(img)
    p=ease(tt/0.45)
    if p<=0: return
    a=int(255*p)
    d.text((X0,YF),f'OBRA {num}',font=B(34),fill=GOLD+(a,))
    lw=int(880*ease((tt-0.1)/0.7)); d.rectangle([X0,YF+56,X0+lw,YF+59],fill=GOLD+(a,))
    dy=int(30*(1-ease((tt-0.15)/0.5)))
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    q=ease((tt-0.15)/0.5)
    ld.text((X0,YF+76+dy),titulo,font=A(92),fill=WHITE+(int(255*q),))
    ld.text((X0,YF+196+dy),sub,font=M(42),fill=SOFT+(int(255*q),))
    img.alpha_composite(lay)
    yy=YF+268
    for i,(lab,val) in enumerate(filas):
        t0=0.6+i*0.35
        if tt<t0: continue
        d.text((X0,yy+4),lab,font=B(30),fill=GOLD)
        type_text(d,(X0+210,yy-4),val,M(40),WHITE,(tt-t0)/0.6)
        yy+=60
    if etapas:
        q=ease((tt-0.5)/0.5)
        yb=YF+268+len(filas)*60+34
        n=len(etapas); seg=840/(n-1) if n>1 else 0
        d.line([X0+8,yb,X0+8+840,yb],fill=(255,255,255,int(90*q)),width=3)
        # avance dorado hasta la etapa actual
        prog=(etapa-1+ease(etapa_t/0.6))*seg if etapa>0 else 0
        if etapa>=0: d.line([X0+8,yb,X0+8+prog,yb],fill=GOLD+(int(255*q),),width=5)
        for j,e in enumerate(etapas):
            cx=X0+8+j*seg; on=j<=etapa and (j<etapa or etapa_t>0.3 or j==0)
            r=13 if on else 9
            d.ellipse([cx-r,yb-r,cx+r,yb+r],fill=(GOLD if on else (150,160,180))+(int(255*q),))
            f=B(30) if j==etapa else M(28)
            anc='lm' if j==0 else ('rm' if j==n-1 else 'mm')
            d.text((cx,yb+44),e,font=f,fill=(GOLD if j==etapa else (220,225,235))+(int(255*q),),anchor=anc)

def stamp(img,tt,txt,t0=0.2):
    p=ease((tt-t0)/0.35)
    if p<=0: return
    d=ImageDraw.Draw(img); f=B(30); w=d.textlength(txt,font=f)+44
    x,y=W-70-w,150
    d.rounded_rectangle([x,y,x+w,y+58],radius=29,outline=GOLD+(int(255*p),),width=3,fill=(8,42,92,int(150*p)))
    d.text((x+w/2,y+29),txt,font=f,fill=WHITE+(int(255*p),),anchor='mm')

# ---------- plano
SHOTS=[]; T=[]
def shot(clip,ss,dur,fn,speed=1.0,z0=1.0,z1=1.06):
    SHOTS.append((clip,ss,dur,speed,z0,z1,fn))

def f_hook(img,tt,gt):
    img.alpha_composite(TOPG)
    lg=LOGOC.resize((210,210),Image.LANCZOS); p=ease(tt/0.4)
    if p>0: lg.putalpha(lg.getchannel('A').point(lambda v:int(v*p))); img.alpha_composite(lg,(70,110))
    img.alpha_composite(GRAD); d=ImageDraw.Draw(img)
    q=ease((tt-0.25)/0.5); dy=int(40*(1-q))
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    ld.text((X0,1290+dy),'PROYECTOS RACKSA ECUADOR',font=B(34),fill=GOLD+(int(255*q),))
    q2=ease((tt-0.45)/0.5); dy2=int(40*(1-q2))
    ld.text((X0,1350+dy2),'Obras que hablan',font=A(120),fill=WHITE+(int(255*q2),))
    q3=ease((tt-0.65)/0.5); dy3=int(40*(1-q3))
    ld.text((X0,1495+dy3),'por nosotros.',font=A(120),fill=GOLD+(int(255*q3),))
    img.alpha_composite(lay)

E1=['Despacho','Montaje','Entrega']
F1=[('ALCANCE','Rack selectivo'),('TIPO','Nave industrial')]
def obra1(etapa,t_ob0):
    def f(img,tt,gt): ficha(img,gt-t_ob0,'01','Rack selectivo','de la fábrica a la nave',F1,E1,etapa,tt)
    return f
F2=[('ALCANCE','Perchas · escalera'),('PISO','Epóxico')]
def obra2(lbl,t_ob0):
    def f(img,tt,gt):
        ficha(img,gt-t_ob0,'02','Bodega completa','perchas, escalera y piso epóxico',F2)
        if lbl: stamp(img,tt,lbl)
    return f
F3=[('ALCANCE','Rack selectivo'),('ESTADO','En operación')]
def obra3(t_ob0):
    def f(img,tt,gt): ficha(img,gt-t_ob0,'03','Rack en operación','cargado y trabajando',F3)
    return f

# tiempos de cada obra (se calculan al construir)
t=0
def add(clip,ss,dur,fn,**k):
    global t; shot(clip,ss,dur,fn,**k); T.append((t,t+dur)); t+=dur
add('06',0.5,2.4,f_hook,speed=1.15)
o1=t
add('08',1.0,2.3,obra1(0,o1))
add('05',2.6,2.4,obra1(1,o1))
add('07',0.4,2.6,obra1(2,o1),speed=1.1)
o2=t
add('15',0.0,4.1,obra2('ANTES',o2),speed=0.8,z1=1.08)
add('16',1.5,2.3,obra2('DESPUÉS',o2),speed=1.1)
add('17',1.0,2.6,obra2(None,o2))
o3=t
add('20',0.8,3.0,obra3(o3))
add('20',5.5,2.8,obra3(o3))
add('20',9.0,2.5,obra3(o3))
add('20',11.8,3.0,obra3(o3),z0=1.04,z1=1.12)
T_MAP=t; D_MAP=2.9; D_CIE=3.6
TOT=t+D_MAP+D_CIE

# ---------- mapa
MAPA=mapa(470,(-81.2,-75.1,-5.1,1.5),fill=GOLD,borde=NAVY,lw=3)
GALA=mapa(200,(-92.1,-89.1,-1.5,0.7),fill=GOLD,borde=NAVY,lw=2)
def f_mapa(last,tt):
    bgi=last.filter(ImageFilter.GaussianBlur(28)).convert('RGBA')
    bgi.alpha_composite(Image.new('RGBA',(W,H),NAVY+(205,)))
    d=ImageDraw.Draw(bgi)
    p=ease(tt/0.6)
    # tarjeta 2D con el mapa real
    cx,cy=W//2,760
    m=MAPA.copy(); m.putalpha(m.getchannel('A').point(lambda v:int(v*p)))
    g=GALA.copy(); g.putalpha(g.getchannel('A').point(lambda v:int(v*p)))
    bgi.alpha_composite(m,(cx-m.width//2+60,int(cy-m.height//2+40*(1-p))))
    bgi.alpha_composite(g,(cx-m.width//2-200,int(cy-120+40*(1-p))))
    d.text((cx-m.width//2-100,cy-150),'Galápagos',font=M(24),fill=SOFT+(int(200*p),),anchor='mm')
    q=ease((tt-0.35)/0.5)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    ld.text((W//2,1170+30*(1-q)),'A NIVEL NACIONAL · 24 PROVINCIAS',font=B(36),fill=GOLD+(int(255*q),),anchor='mm')
    q2=ease((tt-0.55)/0.5)
    ld.text((W//2,1270+30*(1-q2)),'Más de 500 clientes',font=A(104),fill=WHITE+(int(255*q2),),anchor='mm')
    ld.text((W//2,1390+30*(1-q2)),'confían en nuestras obras.',font=M(46),fill=SOFT+(int(255*q2),),anchor='mm')
    bgi.alpha_composite(lay)
    return bgi

def render(out,only=None):
    p=None
    if only is None:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
            '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    last=None; prev_last=None
    for si,((clip,ss,dur,speed,z0,z1,fn),(t0,t1)) in enumerate(zip(SHOTS,T)):
        if only is not None and not (t0<=only<t1) and not (only>=T_MAP and si==len(SHOTS)-1): continue
        frs=load(clip,ss,dur,speed)
        for k,fr in enumerate(frs):
            tt=k/FPS; gt=t0+tt
            if only is not None and abs(gt-only)>0.5/FPS: last=fr; continue
            im=zoom(fr,z0+(z1-z0)*eio(tt/dur)).convert('RGBA')
            # transición barrido entre obras (primeros 5 cuadros)
            if si in (1,4,7) and k<6 and prev_last is not None:
                q=eio(k/6); sh=int(W*q)
                b=Image.new('RGBA',(W,H)); b.paste(prev_last,(-sh,0)); b.paste(im,(W-sh,0))
                im=b.filter(ImageFilter.BoxBlur(int(18*math.sin(math.pi*q))+0))
            fn(im,tt,gt)
            if only is not None: im.convert('RGB').save(out); return
            p.stdin.write(im.convert('RGB').tobytes()); last=fr
        prev_last=zoom(frs[-1],z1).convert('RGBA')
        print('shot',si,flush=True)
    for k in range(int(D_MAP*FPS)):
        tt=k/FPS
        if only is not None and abs(T_MAP+tt-only)>0.5/FPS: continue
        im=f_mapa(last,tt)
        if only is not None: im.convert('RGB').save(out); return
        p.stdin.write(im.convert('RGB').tobytes())
    mlast=f_mapa(last,D_MAP)
    for k in range(int(D_CIE*FPS)):
        tt=k/FPS
        if only is not None and abs(T_MAP+D_MAP+tt-only)>0.5/FPS: continue
        im=CIERRE if tt>0.4 else Image.blend(mlast.convert('RGB'),CIERRE,tt/0.4)
        if only is not None: im.convert('RGB').save(out); return
        p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close(); p.wait()

if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else HERE+'/video_mudo.mp4'
    only=float(sys.argv[2]) if len(sys.argv)>2 else None
    print('dur',TOT)
    render(out,only)
