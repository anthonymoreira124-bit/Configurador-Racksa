# Reel «Mientras todos están de vacaciones…» (tendencia 'while they're out partying', dic-2026).
# Clips reales de obra Racksa, cortes secos, texto nativo centrado. Uso: python3 vacaciones.py salida.mp4 [t_preview...]
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comun import *
V=BANCO+'videos/'
CLIPS=[(V+'1VuQAKF8tubzt_rI66zZzi9RTYFRPsG6T.mp4',0.3,3.0),   # armando perchas
       (V+'1kC6ukfG5mZu5ZtyS7fhsEQTyMbKFi753.mp4',6.0,3.0),   # descarga del camión
       (V+'hearth_75a2b4fc.mp4',0.5,3.0),                      # pulido piso epóxico
       (V+'hearth_fc8eae9b_proyecto_escalera.mp4',1.0,3.0),    # escalera tipo avión
       (V+'1JSzEqKQTGq1ZIRcL1Dovhs_p7O7Lr-2W.mp4',3.0,3.6)]    # rack listo
TXT=[(0.0,6.0,['mientras todos están','de vacaciones…']),
     (6.0,12.0,['nosotros dejamos','tu bodega lista','para enero']),
     (12.0,15.6,['agenda hoy tu','visita técnica'])]
GT=grad_top(900,120)

def txt(im,t):
    for t0,t1,ls in TXT:
        if t0<=t<t1:
            tt=t-t0; a=int(255*min(ease(tt/0.25),ease((t1-t)/0.2) if t1-t<0.2 else 1))
            y=520-(len(ls)-1)*42
            for k,l in enumerate(ls):
                texto_sombra(im,(W/2,y+k*84),l,M(66),WHITE+(a,),anchor='mm',sombra=200,blur=10,off=(0,3))
    if t>=12.0:
        a=int(255*ease((t-12.3)/0.4))
        lg=LOGOC.resize((260,260),Image.LANCZOS); lg.putalpha(lg.getchannel('A').point(lambda v:v*a//255))
        im.alpha_composite(lg,((W-260)//2,1380))
        texto_sombra(im,(W/2,1690),'A nivel nacional · 24 provincias',B(40),GOLD+(a,),anchor='mm',sombra=220)

def main(out,prev):
    frames=[]
    for p,ss,d in CLIPS: frames+=clip(p,ss,d)
    if prev:
        for ts in prev:
            t=float(ts); im=frames[int(t*FPS)].convert('RGBA'); im.alpha_composite(GT); txt(im,t); im.convert('RGB').save(f'prev_vac_{ts}.jpg',quality=85)
        return
    s=Salida(out); last=None
    for i,fr in enumerate(frames):
        t=i/FPS; z=1.0+0.035*((t%3.0)/3.0)
        im=push(fr,1,1.0,z).convert('RGBA'); im.alpha_composite(GT); txt(im,t); s.put(im); last=im
    cierre(s,last); s.close(); print('ok',out,s.n/FPS)

if __name__=='__main__': main(sys.argv[1],sys.argv[2:])
