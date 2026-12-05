# «El mejor regalo para tu empresa» — tendencia papel de regalo que se rasga (dic-2026).
# Uso: python3 regalo.py reel salida.mp4 [t_preview...]   |   python3 regalo.py foto salida.jpg
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comun import *
CAV=lambda s:ImageFont.truetype(R+'publicidad/videos/exports/fuente_2026-11-10_fermin_doodle_ep1_escenas/fonts/Caveat.ttf',int(s))
FOTO=BANCO+'1zs7Pcb8qgCswVTh4ERrZs-8ldvGKIQZa.jpg'   # reel
FOTO45=BANCO+'1P1dL7YrMG1dZCQ6DIipyAz0V75eoO0kT.jpg'  # foto 4:5
FIBRA=(244,240,230)

def papel(w,h,S=1):
    """Papel de regalo azul Racksa con rayas doradas finas y copos blancos, con arrugas suaves."""
    im=Image.new('RGB',(w,h),BLUE); d=ImageDraw.Draw(im)
    st=int(90*S)
    for k in range(-h//st-2,w//st+3):
        x=k*st; d.line([(x,0),(x+h,h)],fill=(26,92,180),width=int(26*S)); d.line([(x+int(40*S),0),(x+int(40*S)+h,h)],fill=GOLD,width=max(2,int(4*S)))
    rnd=random.Random(3)
    for _ in range(int(w*h/(9000*S*S))):
        x,y=rnd.uniform(0,w),rnd.uniform(0,h); r=rnd.uniform(3,6)*S
        for a in range(3):
            an=a*math.pi/3; d.line([(x-r*math.cos(an),y-r*math.sin(an)),(x+r*math.cos(an),y+r*math.sin(an))],fill=(235,242,255),width=max(1,int(1.6*S)))
    # arrugas / sombreado
    n=np.zeros((h//8+1,w//8+1),np.float32); rr=np.random.RandomState(5)
    n+=rr.normal(0,1,n.shape); sh=Image.fromarray(np.uint8(np.clip(128+n*18,0,255))).resize((w,h),Image.BICUBIC).filter(ImageFilter.GaussianBlur(14*S))
    a=np.asarray(im).astype(np.float32)*(np.asarray(sh).astype(np.float32)[...,None]/128.0)
    return Image.fromarray(np.uint8(np.clip(a,0,255)))

def cinta(img,cx,cy,S=1,vertical=True,horizontal=True,lazo=True):
    d=ImageDraw.Draw(img); w,h=img.size; bw=int(70*S)
    def banda(box,hor):
        d.rectangle(box,fill=(214,165,8))
        if hor: d.rectangle([box[0],box[1]+int(8*S),box[2],box[3]-int(8*S)],fill=GOLD); d.rectangle([box[0],box[1]+int(30*S),box[2],box[1]+int(34*S)],fill=(255,228,120))
        else: d.rectangle([box[0]+int(8*S),box[1],box[2]-int(8*S),box[3]],fill=GOLD); d.rectangle([box[0]+int(30*S),box[1],box[0]+int(34*S),box[3]],fill=(255,228,120))
    if vertical: banda([cx-bw//2,0,cx+bw//2,h],False)
    if horizontal: banda([0,cy-bw//2,w,cy+bw//2],True)
    if lazo:
        L=Image.new('RGBA',(int(420*S),int(260*S)),(0,0,0,0)); g=ImageDraw.Draw(L); lw,lh=L.size
        for sgn in (-1,1):
            x0=lw/2+sgn*20*S
            box=[min(x0,x0+sgn*190*S),20*S,max(x0,x0+sgn*190*S),170*S]
            g.ellipse(box,fill=(214,165,8)); g.ellipse([box[0]+22*S,box[1]+22*S,box[2]-22*S,box[3]-22*S],fill=(160,120,0))
            g.polygon([(lw/2,110*S),(lw/2+sgn*110*S,250*S),(lw/2+sgn*60*S,250*S)],fill=(214,165,8))
        g.ellipse([lw/2-40*S,60*S,lw/2+40*S,140*S],fill=GOLD)
        sh=Image.new('RGBA',L.size,(0,0,0,0)); sh.putalpha(L.getchannel('A').point(lambda v:v*90//255)); sh=sh.filter(ImageFilter.GaussianBlur(8*S))
        img.paste(sh,(int(cx-lw/2+8*S),int(cy-100*S+10*S)),sh); img.paste(L,(int(cx-lw/2),int(cy-100*S)),L)

def etiqueta(S=1):
    w,h=int(380*S),int(220*S); T=Image.new('RGBA',(w+int(60*S),h+int(60*S)),(0,0,0,0)); d=ImageDraw.Draw(T)
    o=int(30*S)
    d.polygon([(o+40*S,o),(o+w,o),(o+w,o+h),(o+40*S,o+h),(o,o+h/2)],fill=(250,246,236),outline=(200,190,170))
    d.ellipse([o+22*S,o+h/2-9*S,o+40*S,o+h/2+9*S],fill=(200,190,170))
    d.text((o+70*S,o+28*S),'Para: tu bodega',font=CAV(46*S),fill=NAVY)
    d.text((o+70*S,o+110*S),'De: Racksa Ecuador',font=CAV(46*S),fill=(180,50,30))
    return T

def jag(n,amp,seed):
    r=random.Random(seed); x=0; out=[]
    for i in range(n): x=max(-amp,min(amp,x+r.uniform(-amp*0.6,amp*0.6))); out.append(x)
    return out

# ======================= REEL =======================
PAPEL=None
def prep_reel():
    global PAPEL,FT,JX,ETQ
    P=papel(W,H); P=P.convert('RGBA'); cinta(P,W//2-170,760); PAPEL=P
    ETQ=etiqueta(1.25)
    FT=foto(FOTO,cx=0.35,cy=0.5)
    global VID
    VID=clip(BANCO+'videos/hearth_fcd733ee_proyecto_recorrido.mp4',5.5,T_FOTO+0.2)  # recorrido bodega terminada (v2)
    ys=list(range(0,H+40,30)); jx=jag(len(ys),38,11)
    JX=[(W*0.60+jx[i]+(y-H/2)*0.05,y) for i,y in enumerate(ys)]

T_SHAKE,T_RAS,T_ABRE,T_FOTO=2.2,0.7,0.75,6.2
def mitad(lado,gap_y,gap,fib=True):
    """Polígono de la mitad izquierda/derecha del papel con borde rasgado."""
    pts=[(x-(gap(y)/2 if lado<0 else -gap(y)/2),y) for x,y in JX]
    if lado<0: poly=[(-20,-20)]+[(pts[0][0],-20)]+pts+[(pts[-1][0],H+20),(-20,H+20)]
    else: poly=[(W+20,-20)]+[(pts[0][0],-20)]+pts+[(pts[-1][0],H+20),(W+20,H+20)]
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(poly,fill=255)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); lay.paste(PAPEL,(0,0),m)
    if fib: ImageDraw.Draw(lay).line(pts,fill=FIBRA+(255,),width=9,joint='curve')
    return lay

def f_regalo(t):
    base=VID[0].convert('RGBA')
    if t<T_SHAKE:
        im=Image.new('RGBA',(W,H)); ang=0.7*math.sin(t*9)*min(1,t/0.6); P=PAPEL.rotate(ang,Image.BICUBIC,expand=False,fillcolor=BLUE+(255,)).resize((int(W*1.04),int(H*1.04)))
        im.paste(P,(-int(W*0.02),-int(H*0.02)))
        sw=8*math.sin(t*2.4)
        e=ETQ.rotate(sw,Image.BICUBIC,expand=True); im.alpha_composite(e,(330,1080))
        DD(im).line([(W//2-170,760),(330+40,1080+e.height//2)],fill=(214,165,8,255),width=4)
        a=int(255*ease((t-0.3)/0.5)); texto_sombra(im,(W/2,330),'Ábrelo.',A(150),WHITE+(a,),anchor='mm')
        return im
    t2=t-T_SHAKE
    if t2<T_RAS:
        p=ease(t2/T_RAS); ylim=p*H
        gap=lambda y: (18 if y<ylim else 0)
        im=base.copy()
        for lado in (-1,1): im.alpha_composite(mitad(lado,ylim,gap))
        e=ETQ.rotate(4,Image.BICUBIC,expand=True); im.alpha_composite(e,(330,1080))
        return im
    t3=t2-T_RAS
    if t3<T_ABRE:
        p=eio(t3/T_ABRE); im=base.copy(); g=lambda y:18
        for lado in (-1,1):
            h=mitad(lado,H,g); dx=int(lado*W*1.1*p); ang=-lado*14*p
            h=h.rotate(ang,Image.BICUBIC,center=(W/2+lado*W/2,H),translate=(dx,int(120*p)))
            sh=Image.new('RGBA',(W,H),(0,0,0,0)); sh.putalpha(h.getchannel('A').point(lambda v:v*110//255)); sh=sh.filter(ImageFilter.GaussianBlur(18))
            im.alpha_composite(sh,(0,0)); im.alpha_composite(h)
        if lado and p<0.6:
            e=ETQ.rotate(4+30*p,Image.BICUBIC,expand=True); im.alpha_composite(e,(330+int(500*p),1080+int(300*p)))
        return im
    t4=t3-T_ABRE
    return f_foto(min(t4,T_FOTO-1e-3))

GB=None
def f_foto(tt):
    global GB
    if GB is None: GB=grad_bottom(860,240)
    im=push(VID[min(len(VID)-1,int(tt*FPS))],1,1.0,1.0+0.04*tt/T_FOTO).convert('RGBA'); im.alpha_composite(GB)
    X=70; d=DD(im)
    a=int(255*ease((tt-0.3)/0.4))
    d.text((X,1180),'E L   M E J O R   R E G A L O   P A R A   T U   E M P R E S A',font=B(30),fill=GOLD+(a,))
    d.rectangle([X,1226,X+int(300*ease((tt-0.4)/0.6)),1230],fill=GOLD+(a,))
    mascara(im,(X,1250),'UNA BODEGA',A(150),WHITE+(255,),(tt-0.6)/0.5)
    if tt>1.1:
        s=back((tt-1.1)/0.45); f=A(int(150*s)+1); d=DD(im); bb=d.textbbox((X+24,1430),'QUE RINDE',font=f)
        d.rectangle([bb[0]-24,bb[1]-16,bb[2]+24,bb[3]+16],fill=GOLD); d.text((X+24,1430),'QUE RINDE',font=f,fill=NAVY)
    a2=int(255*ease((tt-1.9)/0.5)); d=DD(im)
    d.text((X,1650),'Racks · Piso epóxico · Equipos de carga',font=M(38),fill=WHITE+(a2,))
    d.text((X,1705),'A nivel nacional',font=B(40),fill=GOLD+(a2,))
    if a2>0:
        m=MAPA.resize((210,int(210*MAPA.height/MAPA.width))); m.putalpha(m.getchannel('A').point(lambda v:v*a2//255)); im.alpha_composite(m,(W-60-m.width,1540))
    return im

def reel(out,prev):
    prep_reel(); TOT=T_SHAKE+T_RAS+T_ABRE+T_FOTO
    if prev:
        for ts in prev: f_regalo(float(ts)).convert('RGB').save(f'prev_regalo_{ts}.jpg',quality=85)
        return
    s=Salida(out); last=None
    for i in range(int(TOT*FPS)): last=f_regalo(i/FPS); s.put(last)
    cierre(s,last); s.close(); print('ok',out,s.n/FPS)

# ======================= FOTO 4:5 =======================
def foto45(out):
    S=2; FW,FH=1080*S,1350*S
    sys.path.insert(0,R+'publicidad/pie_racksa'); from pie_racksa import pie
    im=Image.open(FOTO45).convert('RGB'); w,h=im.size
    # zona de foto: de y=300 a 1170 (870 px) -> ventana de 1080x870
    tw,th=FW,870*S+200*S; s=max(tw/w,th/h); im=im.resize((int(w*s),int(h*s)),Image.LANCZOS)
    x0=int((im.width-tw)*0.5); y0=int((im.height-th)*0.5); ph=im.crop((x0,y0,x0+tw,y0+th)).filter(ImageFilter.UnsharpMask(2,60,2))
    bg=Image.new('RGBA',(FW,FH),WHITE+(255,)); bg.paste(ph,(0,260*S))
    P=papel(FW,FH,S).convert('RGBA')
    # papel superior (rasgado abajo) y franja inferior (rasgada arriba)
    def rasgo(y0,amp,seed,arriba):
        jx=jag(80,amp*S,seed); pts=[(i*FW/79,y0*S+jx[i]) for i in range(80)]
        poly=([(0,-10)]+[(FW,-10)]+pts[::-1]) if arriba else ([(0,FH+10),(FW,FH+10)]+pts[::-1])
        m=Image.new('L',(FW,FH),0); ImageDraw.Draw(m).polygon(poly,fill=255)
        lay=Image.new('RGBA',(FW,FH),(0,0,0,0)); lay.paste(P,(0,0),m)
        ImageDraw.Draw(lay).line(pts,fill=FIBRA+(255,),width=9*S,joint='curve')
        sh=Image.new('RGBA',(FW,FH),(0,0,0,0)); sh.putalpha(lay.getchannel('A').point(lambda v:v*120//255)); sh=sh.filter(ImageFilter.GaussianBlur(14*S))
        bg.alpha_composite(sh,(0,8*S if arriba else -8*S)); bg.alpha_composite(lay)
    rasgo(400,20,21,True); rasgo(1075,14,33,False)
    # cinta horizontal + lazo en el papel superior (derecha)
    top=Image.new('RGBA',(FW,FH),(0,0,0,0))
    cv=Image.new('RGBA',(FW,int(360*S)),(0,0,0,0)); cinta(cv,int(915*S),int(150*S),S*0.8,vertical=True,horizontal=False,lazo=True)
    m=bg.crop((0,0,FW,int(360*S)));
    bg.alpha_composite(cv.crop((0,0,FW,int(360*S))),(0,0))
    d=DD(bg)
    d.rounded_rectangle([36*S,30*S,720*S,372*S],radius=22*S,fill=NAVY+(235,))
    d.rounded_rectangle([150*S,1093*S,930*S,1152*S],radius=28*S,fill=NAVY+(235,))
    lg=LOGOC.resize((170*S,170*S),Image.LANCZOS); bg.alpha_composite(lg,(50*S,44*S))
    d.text((245*S,60*S),'E L   M E J O R   R E G A L O',font=B(24*S),fill=GOLD)
    d.text((245*S,92*S),'P A R A   T U   E M P R E S A',font=B(24*S),fill=GOLD)
    texto_sombra(bg,(243*S,128*S),'UNA BODEGA',A(96*S),WHITE,blur=6*S,off=(0,3*S))
    f=A(96*S); bb=d.textbbox((50*S+24*S,248*S),'QUE RINDE',font=f)
    d.rectangle([bb[0]-20*S,bb[1]-10*S,bb[2]+20*S,bb[3]+10*S],fill=GOLD); d.text((50*S+24*S,248*S),'QUE RINDE',font=f,fill=NAVY)
    d.text((540*S,1122*S),'Racks  ·  Piso epóxico  ·  Equipos de carga',font=B(30*S),fill=WHITE,anchor='mm')
    pie(bg,fy=1170,S=S)
    bg.convert('RGB').resize((1080,1350),Image.LANCZOS).save(out,quality=94)
    bg.convert('RGB').save(out.replace('.jpg','_HQ.jpg'),quality=94)
    print('ok',out)

if __name__=='__main__':
    if sys.argv[1]=='reel': reel(sys.argv[2],sys.argv[3:])
    else: foto45(sys.argv[2])
