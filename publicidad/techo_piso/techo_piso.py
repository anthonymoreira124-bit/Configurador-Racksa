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
# pie navy con mapa del Ecuador por provincias
import json
PROV=json.load(open('/mnt/project-files/racksa_proyecto/publicidad/redes/pedidos/2026-12-02_techo_piso/ecuador_provincias.geojson'))
def mapa(w,caja,fill=GOLD,borde=NAVY,lw=1.6):
    lon0,lon1,lat0,lat1=caja; h=int(w*(lat1-lat0)/(lon1-lon0))
    pt=lambda lo,la:((lo-lon0)/(lon1-lon0)*w,(lat1-la)/(lat1-lat0)*h)
    im=Image.new('RGBA',(w,h),(0,0,0,0)); dm=ImageDraw.Draw(im)
    rings=lambda g:[p[0] for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']])]
    for f in PROV['features']:
        for an in rings(f['geometry']):
            xy=[pt(*q[:2]) for q in an]
            if len(xy)>2: dm.polygon(xy,fill=fill+(255,))
    for f in PROV['features']:
        for an in rings(f['geometry']):
            xy=[pt(*q[:2]) for q in an]
            if len(xy)>2: dm.line(xy+[xy[0]],fill=borde+(255,),width=int(lw*S),joint='curve')
    return im
d=ImageDraw.Draw(bg); fy=1170*S
d.rectangle((0,fy,W,H),fill=NAVY); d.rectangle((0,fy,W,fy+5*S),fill=GOLD)
LT=(215,225,240)
# columna 1: teléfonos apilados
d.text((X0,fy+22*S),'LLÁMANOS',font=PB(15),fill=GOLD)
def wa(sz):
    Z=sz*4; ic=Image.new('RGBA',(Z,Z),(0,0,0,0)); di=ImageDraw.Draw(ic)
    di.ellipse((0,0,Z-1,Z-1),fill=(37,211,102))
    c=Z/2; r=Z*.30; lw=int(Z*.065)
    di.polygon([(c-r*.80,c+r*.45),(c-r*1.12,c+r*1.12),(c-r*.30,c+r*.85)],fill=WHITE)
    di.ellipse((c-r,c-r,c+r,c+r),outline=WHITE,width=lw)
    # auricular: arco grueso con extremos redondeados
    hr=r*.50; hw=int(Z*.085)
    di.arc((c-hr,c-hr,c+hr,c+hr),100,220,fill=WHITE,width=hw)
    import math
    for ang in (100,220):
        a_=math.radians(ang); px=c+(hr-hw/2)*math.cos(a_); py=c+(hr-hw/2)*math.sin(a_)
        e=hw*.75; di.ellipse((px-e,py-e,px+e,py+e),fill=WHITE)
    return ic.resize((sz,sz),Image.LANCZOS)
ic=wa(27*S)
for i,t in enumerate(['099 182 0185','099 399 9091','093 995 7939']):
    yy=fy+46*S+i*36*S
    bg.alpha_composite(ic,(X0,yy+6*S)); d=ImageDraw.Draw(bg)
    d.text((X0+36*S,yy),t,font=PB(27),fill=WHITE)
c2x=X0+292*S; d.line((c2x,fy+26*S,c2x,H-24*S),fill=GOLD,width=2*S)
# columna 2: correo y web
cx2=c2x+26*S
d.text((cx2,fy+22*S),'ESCRÍBENOS',font=PB(15),fill=GOLD)
d.text((cx2,fy+48*S),'proyectos@racksaecuador.com.ec',font=PM(19),fill=WHITE)
d.text((cx2,fy+92*S),'VISÍTANOS',font=PB(15),fill=GOLD)
d.text((cx2,fy+118*S),'www.racksaecuador.com.ec',font=PM(19),fill=WHITE)
# columna 3: mapa
m=mapa(112*S,(-81.15,-75.15,-5.05,1.5)); mx=W-X0-m.width; my=fy+(H-fy-m.height)//2+3*S
c3x=mx-150*S; d.line((c3x,fy+26*S,c3x,H-24*S),fill=GOLD,width=2*S)
bg.alpha_composite(m,(mx,my))
g=mapa(32*S,(-92.1,-89.2,-1.5,0.7),lw=1.0); bg.alpha_composite(g,(mx-24*S,my+10*S))
d=ImageDraw.Draw(bg)
d.text((c3x+18*S,fy+48*S),'A NIVEL',font=PB(18),fill=GOLD)
d.text((c3x+18*S,fy+72*S),'NACIONAL',font=PB(18),fill=GOLD)
d.text((c3x+18*S,fy+100*S),'24 provincias',font=PM(14),fill=LT)
out=bg.convert('RGB'); out.save('techo_piso_2x.jpg',quality=95)
out.resize((1080,1350),Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.6,40,1)).save('techo_piso.jpg',quality=96)
