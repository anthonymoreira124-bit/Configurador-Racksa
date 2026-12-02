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
d.text((X0,38*S),'UN MISMO ALIADO',font=PB(19),fill=BLUE)
d.rectangle((X0,72*S,X0+70*S,76*S),fill=GOLD)
d.text((X0,86*S),'Tu galpón, completo:',font=PB(56),fill=NAVY)
d.text((X0,152*S),'del techo al piso.',font=PB(56),fill=BLUE)

def bloque(y,h,f,k,t,cx=.5,cy=.5):
    d=ImageDraw.Draw(bg)
    d.text((X0,y),k,font=PB(26),fill=BLUE)
    kw=d.textlength(k,font=PB(26))
    d.text((X0+kw+10*S,y),t,font=PB(26),fill=NAVY)
    py=y+44*S
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rectangle((X0+6*S,py+6*S,W-X0+6*S,py+h+6*S),fill=(0,0,0,60)); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7*S)))
    d=ImageDraw.Draw(bg); d.rectangle((X0,py,W-X0,py+h),fill=NAVY)
    b=6*S; bg.paste(cover(f,W-2*X0-2*b,h-2*b,cx,cy),(X0+b,py+b))
    return y+17*S
h=400*S
c1=bloque(232*S,h,'150zbpNfVYYtV6g5k48Z7qcZSBTrzM0VY.jpg','ARRIBA:','aire fresco con extractores eólicos',.5,.55)
c2=bloque(696*S,h,'1P1dL7YrMG1dZCQ6DIipyAz0V75eoO0kT.jpg','ABAJO:','rack selectivo y piso epóxico que brilla',.5,.75)
# línea dorada vertical que une techo y piso
d=ImageDraw.Draw(bg); lx=18*S
d.line((lx,c1,lx,c2),fill=GOLD,width=4*S)
for cy_ in (c1,c2): d.ellipse((lx-9*S,cy_-9*S,lx+9*S,cy_+9*S),fill=GOLD,outline=NAVY,width=2*S)
# pie oficial (plantilla)
import sys; sys.path.insert(0,'/mnt/project-files/racksa_proyecto/publicidad/pie_racksa'); from pie_racksa import pie
pie(bg,fy=1170,S=S)
out=bg.convert('RGB'); out.save('techo_piso_2x.jpg',quality=95)
out.resize((1080,1350),Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.6,40,1)).save('techo_piso.jpg',quality=96)
