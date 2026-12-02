# Soluciones integrales para tu bodega (4:5) - formato "separadores de archivador"
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
R='/mnt/project-files/racksa_proyecto/'; B=R+'publicidad/banco/'; FD=R+'logo/navidad/recursos/'
S=2; W,H=1080*S,1350*S
NAVY=(8,42,92); BLUE=(15,76,157); GOLD=(250,199,12); WHITE=(255,255,255); PAPER=(245,243,238)
PB=lambda s:ImageFont.truetype(FD+'Poppins-Bold.ttf',int(s*S)); P6=lambda s:ImageFont.truetype(FD+'Poppins-600.ttf',int(s*S))
PM=lambda s:ImageFont.truetype(R+'publicidad/fonts/Poppins-Medium.ttf',int(s*S))
def cover(f,w,h,cx=.5,cy=.5):
    im=Image.open(B+f).convert('RGB')
    r=max(w/im.width,h/im.height); im=im.resize((round(im.width*r)+1,round(im.height*r)+1),Image.LANCZOS)
    x=int((im.width-w)*cx); y=int((im.height-h)*cy); im=im.crop((x,y,x+w,y+h))
    im=ImageEnhance.Contrast(im).enhance(1.06); im=ImageEnhance.Color(im).enhance(1.06)
    return im.filter(ImageFilter.UnsharpMask(2,70,2))
bg=Image.new('RGBA',(W,H),PAPER+(255,)); d=ImageDraw.Draw(bg)
# cabecera
X0=40*S
lg=Image.open(R+'logo/navidad/RACKSA_LOGO_NAVIDAD_OFICIAL_circular.png').convert('RGBA')
ls=196*S; lg=lg.resize((ls,ls),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,70,2))
ring=Image.new('RGBA',(ls+10*S,ls+10*S),(0,0,0,0)); ImageDraw.Draw(ring).ellipse((0,0,ls+10*S-1,ls+10*S-1),fill=NAVY+(255,))
bg.alpha_composite(ring,(W-X0-ls-5*S,20*S)); bg.alpha_composite(lg,(W-X0-ls,25*S))
d.text((X0,38*S),'TODO PARA TU BODEGA, EN UN SOLO LUGAR',font=PB(19),fill=BLUE)
d.rectangle((X0,72*S,X0+70*S,76*S),fill=GOLD)
d.text((X0,86*S),'Soluciones integrales',font=PB(56),fill=NAVY)
d.text((X0,152*S),'para tu bodega',font=PB(56),fill=BLUE)
# separadores: pestaña + foto con marco
def separador(x,y,w,h,f,num,lab,cx=.5,cy=.5,fs=21,tabw=None):
    th=46*S; tw=tabw or int(w*.78)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
    ds.rounded_rectangle((x+6*S,y+6*S,x+w+6*S,y+h+6*S),8*S,fill=(0,0,0,60)); sh=sh.filter(ImageFilter.GaussianBlur(7*S))
    bg.alpha_composite(sh)
    dd=ImageDraw.Draw(bg)
    # pestaña
    dd.rounded_rectangle((x,y,x+tw,y+th+14*S),12*S,fill=NAVY)
    dd.text((x+16*S,y+th/2+1*S),num,font=PB(fs),fill=GOLD,anchor='lm')
    nx=x+16*S+dd.textlength(num,font=PB(fs))+12*S
    dd.text((nx,y+th/2+1*S),lab,font=PB(fs),fill=WHITE,anchor='lm')
    # cuerpo con marco navy
    by=y+th; dd.rectangle((x,by,x+w,y+h),fill=NAVY)
    b=6*S; ph=cover(f,w-2*b,h-th-2*b,cx,cy); bg.paste(ph,(x+b,by+b))
G=20*S; CW=1000*S
w2=(CW-G)//2; y1=242*S; h1=612*S
separador(X0,y1,w2,h1,'hearth_IMG-20261202-WA0011_escalera_rack.jpg','01','RACKS Y ESCALERAS',.35,.55)
separador(X0+w2+G,y1,w2,h1,'hearth_IMG-20261202-WA0040_apilador.jpg','02','APILADORES',.55,.6)
w3=(CW-2*G)//3; y2=y1+h1+22*S; h2=1212*S-y2
separador(X0,y2,w3,h2,'hearth_95cae7bb_IMG-20260714-WA0021.jpg','03','PISO EPÓXICO',.5,.62,fs=19,tabw=w3)
separador(X0+w3+G,y2,w3,h2,'hearth_2cab1385_canastilla_azul_montacargas.jpg','04','CANASTILLAS',.5,.72,fs=19,tabw=w3)
separador(X0+2*(w3+G),y2,w3,h2,'1nD-ZRi2iYgI7mB7GyyyKONBgNfbKMcs3.jpg','05','MONTACARGAS',.6,.5,fs=19,tabw=w3)
# pie navy
d=ImageDraw.Draw(bg); fy=1232*S
d.rectangle((0,fy,W,H),fill=NAVY); d.rectangle((0,fy,W,fy+5*S),fill=GOLD)
d.text((X0,fy+22*S),'099 182 0185  ·  099 399 9091  ·  093 995 7939',font=PB(26),fill=WHITE)
d.text((X0,fy+64*S),'proyectos@racksaecuador.com.ec   ·   www.racksaecuador.com.ec',font=PM(21),fill=(215,225,240))
d.text((W-X0,fy+22*S),'A NIVEL',font=PB(18),fill=GOLD,anchor='ra')
d.text((W-X0,fy+46*S),'NACIONAL',font=PB(18),fill=GOLD,anchor='ra')
out=bg.convert('RGB'); out.save('soluciones_integrales_bodega_2x.jpg',quality=95)
out.resize((1080,1350),Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.6,40,1)).save('soluciones_integrales_bodega.jpg',quality=96)
