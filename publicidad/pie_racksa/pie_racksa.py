"""Pie de contactos oficial Racksa Ecuador (aprobado por Anthony 2026-12-02).
3 columnas: LLÁMANOS (WhatsApp + 3 teléfonos apilados) | ESCRÍBENOS / VISÍTANOS | A NIVEL NACIONAL + mapa 24 provincias.
Uso:  import sys; sys.path.insert(0,'/mnt/project-files/racksa_proyecto/publicidad/pie_racksa'); from pie_racksa import pie
      pie(bg, fy=1170, S=2)   # bg = Image RGBA de 1080*S x 1350*S; fy en px de 1080 (alto del pie = 1350-fy)
Colores/diseño ajustables por parámetros (fondo, acento, texto) según lo que pida Anthony."""
import os, json
from PIL import Image, ImageDraw, ImageFont
AQ=os.path.dirname(os.path.abspath(__file__)); R='/mnt/project-files/racksa_proyecto/'
FB=R+'logo/navidad/recursos/Poppins-Bold.ttf'; FM=R+'publicidad/fonts/Poppins-Medium.ttf'
NAVY=(8,42,92); GOLD=(250,199,12); WHITE=(255,255,255); LT=(215,225,240)
TEL=['099 182 0185','099 399 9091','093 995 7939']
PROV=json.load(open(os.path.join(AQ,'ecuador_provincias.geojson')))
def mapa(w,caja,fill=GOLD,borde=NAVY,lw=3):
    lon0,lon1,lat0,lat1=caja; h=int(w*(lat1-lat0)/(lon1-lon0))
    pt=lambda lo,la:((lo-lon0)/(lon1-lon0)*w,(lat1-la)/(lat1-lat0)*h)
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    rings=lambda g:[p[0] for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']])]
    for f in PROV['features']:
        for an in rings(f['geometry']):
            xy=[pt(*q[:2]) for q in an]
            if len(xy)>2: d.polygon(xy,fill=fill+(255,))
    for f in PROV['features']:
        for an in rings(f['geometry']):
            xy=[pt(*q[:2]) for q in an]
            if len(xy)>2: d.line(xy+[xy[0]],fill=borde+(255,),width=lw,joint='curve')
    return im
def pie(bg,fy=1170,S=2,fondo=NAVY,acento=GOLD,texto=WHITE,suave=LT,X0=40):
    W,H=bg.size; fy=fy*S; X0=X0*S
    PB=lambda s:ImageFont.truetype(FB,int(s*S)); PM=lambda s:ImageFont.truetype(FM,int(s*S))
    d=ImageDraw.Draw(bg)
    d.rectangle((0,fy,W,H),fill=fondo); d.rectangle((0,fy,W,fy+5*S),fill=acento)
    d.text((X0,fy+22*S),'LLÁMANOS',font=PB(15),fill=acento)
    wa=Image.open(os.path.join(AQ,'whatsapp_circular.png')).convert('RGBA').resize((28*S,28*S),Image.LANCZOS)
    for i,t in enumerate(TEL):
        yy=fy+46*S+i*36*S
        bg.alpha_composite(wa,(X0,yy+6*S)); d=ImageDraw.Draw(bg)
        d.text((X0+37*S,yy),t,font=PB(27),fill=texto)
    c2x=X0+292*S; d.line((c2x,fy+26*S,c2x,H-24*S),fill=acento,width=2*S)
    cx2=c2x+26*S
    d.text((cx2,fy+22*S),'ESCRÍBENOS',font=PB(15),fill=acento)
    d.text((cx2,fy+48*S),'proyectos@racksaecuador.com.ec',font=PM(19),fill=texto)
    d.text((cx2,fy+92*S),'VISÍTANOS',font=PB(15),fill=acento)
    d.text((cx2,fy+118*S),'www.racksaecuador.com.ec',font=PM(19),fill=texto)
    m=mapa(112*S,(-81.15,-75.15,-5.05,1.5),fill=acento,borde=fondo,lw=int(1.6*S)); mx=W-X0-m.width; my=fy+(H-fy-m.height)//2+3*S
    c3x=mx-150*S; d.line((c3x,fy+26*S,c3x,H-24*S),fill=acento,width=2*S)
    bg.alpha_composite(m,(mx,my))
    g=mapa(32*S,(-92.1,-89.2,-1.5,0.7),fill=acento,borde=fondo,lw=S); bg.alpha_composite(g,(mx-24*S,my+10*S))
    d=ImageDraw.Draw(bg)
    d.text((c3x+18*S,fy+48*S),'A NIVEL',font=PB(18),fill=acento)
    d.text((c3x+18*S,fy+72*S),'NACIONAL',font=PB(18),fill=acento)
    d.text((c3x+18*S,fy+100*S),'24 provincias',font=PM(14),fill=suave)
    return bg
