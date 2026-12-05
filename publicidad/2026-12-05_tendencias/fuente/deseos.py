# Reel «Tienes 4 deseos» (tendencia genio / 4 wishes, dic-2026). Uso: python3 deseos.py [salida.mp4] [t_preview ...]
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comun import *

INTRO=3.2; DES=3.6; FIN=3.6
FOTO_INTRO=foto(BANCO+'pexels_5843171_bodega_vacia_piso_sucio.jpg',cy=0.6)
DESEOS=[
 ('PISO EPÓXICO','Brillante, resistente y fácil de limpiar', BANCO+'1vYAQoF2V_m96yfd_k9cBSpONcWm1PCOr.jpg',0.33,0.6),
 ('RACK SELECTIVO','Diseñado bajo normas ANSI/RMI', BANCO+'1s6sBlnUleV88mXTxyetMRdJaJQbC7X01.jpg',0.45,0.5),
 ('APILADOR ELÉCTRICO','Mueve más carga con menos esfuerzo', BANCO+'1izqsB-oLOKKl-rR3VrslVlME5i9Cs7Qj.jpg',0.5,0.5),
 ('SEÑALIZACIÓN DE PISO','Pasillos claros y seguros', BANCO+'17brHGLKX-WyoY08NZHbLgkxh5Hk61Hj5.jpg',0.5,0.5),
]
FOTOS=[foto(p,cx=cx,cy=cy) for _,_,p,cx,cy in DESEOS]
FOTO_FIN=foto(BANCO+'11pDf87TLr70MzOOXDyYz3IFoaC1uxwDA.jpg',cy=0.45)
GB=grad_bottom(980,225); GT=grad_top(430,160)

random.seed(7)
PART=[(random.uniform(0,W),random.uniform(0,H),random.uniform(6,18),random.uniform(0,6.28),random.uniform(20,60)) for _ in range(46)]

def chispa(d,x,y,r,col):
    q=r*0.22
    d.polygon([(x,y-r),(x+q,y-q),(x+r,y),(x+q,y+q),(x,y+r),(x-q,y+q),(x-r,y),(x-q,y-q)],fill=col)

def chispas(img,t,alpha=1.0,n=46):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for x,y,r,ph,v in PART[:n]:
        yy=(y-v*t)%H; tw=0.5+0.5*math.sin(t*3+ph)
        a=int(230*tw*alpha)
        if a>10: chispa(d,x+12*math.sin(t+ph),yy,r*(0.6+0.4*tw),GOLD+(a,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))

def estallido(img,tt,dur=0.55):
    """Deseo concedido: destello dorado + chispas que salen del centro."""
    if tt>dur: return
    p=tt/dur
    img.alpha_composite(Image.new('RGBA',(W,H),(255,250,225,int(235*(1-ease(p))))))
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for k in range(18):
        ang=k*2*math.pi/18+0.3; rr=80+760*ease(p)
        chispa(d,W/2+rr*math.cos(ang),H*0.45+rr*math.sin(ang),26*(1-p)+4,GOLD+(int(255*(1-p)),))
    img.alpha_composite(lay)

def estrella(d,cx,cy,r,fill,outline):
    pts=[]
    for k in range(10):
        rr=r if k%2==0 else r*0.45; a=-math.pi/2+k*math.pi/5
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=fill,outline=outline,width=3)

def hud(img,k,tt):
    d=DD(img)
    a=int(255*ease(tt/0.4))
    d.text((W/2,120),f'DESEO {k+1} DE 4',font=B(34),fill=GOLD+(a,),anchor='mm')
    for j in range(4):
        cx=W/2+(j-1.5)*92
        if j<k or (j==k and tt>0.35):
            sc=back((tt-0.35)/0.4) if j==k else 1
            estrella(d,cx,190,30*sc,GOLD+(a,),GOLD+(a,))
        else:
            estrella(d,cx,190,30,(0,0,0,0),(255,255,255,int(a*0.8)))

def rotulo(img,k,tit,sub,tt):
    X=70; Y=1440; d=DD(img)
    a=int(255*ease((tt-0.25)/0.4))
    d.text((X,Y),f'D E S E O   0 {k+1}',font=B(30),fill=GOLD+(a,))
    lw=int(260*ease((tt-0.3)/0.6)); d.rectangle([X,Y+50,X+lw,Y+54],fill=GOLD+(a,))
    f=A(118 if len(tit)<16 else 96)
    mascara(img,(X,Y+78),tit,f,WHITE+(255,),(tt-0.4)/0.5)
    d=DD(img)
    a2=int(255*ease((tt-0.8)/0.5)); d.text((X,Y+78+(150 if len(tit)<16 else 125)),sub,font=M(40),fill=SOFT+(a2,))

def f_intro(t):
    p=t/INTRO; im=push(FOTO_INTRO,p,1.0,1.07).convert('RGBA')
    im.alpha_composite(veil(70)); chispas(im,t,0.8)
    d=DD(im)
    a=int(255*ease((t-0.2)/0.5))
    texto_sombra(im,(W/2,700),'Querida bodega:',M(54),WHITE+(a,),anchor='mm')
    mascara(im,(W/2,860),'TIENES',A(170),WHITE+(255,),(t-0.6)/0.5,anchor='mm')
    if t>1.1:
        s=back((t-1.1)/0.45); f=A(int(200*s)+1)
        d=DD(im); bb=d.textbbox((W/2,1080),'4 DESEOS',font=f,anchor='mm')
        d.rectangle([bb[0]-34,bb[1]-22,bb[2]+34,bb[3]+22],fill=GOLD)
        d.text((W/2,1080),'4 DESEOS',font=f,fill=NAVY,anchor='mm')
    a3=int(255*ease((t-1.9)/0.5))
    texto_sombra(im,(W/2,1300),'Pídelos bien.',M(46),SOFT+(a3,),anchor='mm')
    return im

def f_deseo(k,tt):
    tit,sub,_,_,_=DESEOS[k]
    im=push(FOTOS[k],tt/DES,1.0,1.09,dx=(0.25 if k%2 else -0.25)).convert('RGBA')
    im.alpha_composite(GB); im.alpha_composite(GT)
    chispas(im,tt+k,0.35,18)
    hud(im,k,tt); rotulo(im,k,tit,sub,tt)
    estallido(im,tt)
    return im

def f_fin(tt):
    im=push(FOTO_FIN,tt/FIN,1.0,1.07,dy=-0.3).convert('RGBA')
    im.alpha_composite(grad_bottom(820,245)); chispas(im,tt,0.6,30)
    a=int(255*ease((tt-0.2)/0.5))
    texto_sombra(im,(W/2,1290),'Tus deseos para 2027,',M(56),WHITE+(a,),anchor='mm')
    if tt>0.6:
        s=back((tt-0.6)/0.45); f=A(int(170*s)+1); d=DD(im)
        bb=d.textbbox((W/2,1440),'CUMPLIDOS',font=f,anchor='mm')
        d.rectangle([bb[0]-34,bb[1]-20,bb[2]+34,bb[3]+20],fill=GOLD)
        d.text((W/2,1440),'CUMPLIDOS',font=f,fill=NAVY,anchor='mm')
    a2=int(255*ease((tt-1.3)/0.5))
    d=DD(im)
    d.text((80,1640),'Más de 500 clientes',font=B(48),fill=WHITE+(a2,))
    d.text((80,1704),'a nivel nacional',font=M(44),fill=GOLD+(a2,))
    if a2>0:
        m=MAPA.copy(); m.putalpha(m.getchannel('A').point(lambda v:v*a2//255)); im.alpha_composite(m,(W-80-m.width,1580))
    estallido(im,tt,0.5)
    return im

def frame(t):
    if t<INTRO: return f_intro(t)
    t2=t-INTRO
    if t2<4*DES: return f_deseo(int(t2//DES),t2%DES)
    return f_fin(min(t2-4*DES,FIN-1e-3))

TOT=INTRO+4*DES+FIN
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else 'deseos.mp4'
    if len(sys.argv)>2:
        for ts in sys.argv[2:]: frame(float(ts)).convert('RGB').save(f'prev_deseos_{ts}.jpg',quality=85)
        sys.exit()
    s=Salida(out); last=None
    for i in range(int(TOT*FPS)):
        last=frame(i/FPS); s.put(last)
    cierre(s,last); s.close(); print('ok',out,s.n/FPS)
