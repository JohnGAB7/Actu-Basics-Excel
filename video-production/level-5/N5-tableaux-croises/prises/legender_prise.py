"""Légendes des étapes sur la prise brute, en plein écran, sans zoom (choix de JG, 25/12/2026).
Les légendes sont dans une zone vide de la grille : ni menus, ni cellules utilisées, ni boîte de dialogue, ni volet des champs.
    cd prises && python3 legender_prise.py fr   (avec n5-tcd-video-fr.mp4 à côté ; en : n5-tcd-video-en.mp4)"""
import subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
LANGUE=sys.argv[1] if len(sys.argv)>1 else "fr"
SRC=f"n5-tcd-video-{LANGUE}.mp4"  # prise brute du PC de JG (bibliothèque, niveau-5-tableaux-croises/prises/)
W,H,FPS=1920,1080,30
CAMS=[(0,999,(0,0,1920,1080))]
_CAMS_ZOOM=[(0,6.5,(0,210,800,660)),(7.3,14.5,(0,0,960,540)),(15.3,28.5,(1060,540,1740,922)),(29.3,34.6,(0,0,1920,1080)),
      (35.4,43.4,(853,330,1920,930)),(44.2,99,(0,290,640,650))]
CAPS=[(0,6.5,"1. Le tableau structuré Contrats : clic dans une cellule"),(6.5,14.5,"2. Onglet Insertion > Tableau croisé dynamique"),
      (14.5,29,"3. Tableau : Contrats · Nouvelle feuille de calcul · OK"),(29,35,"4. Une nouvelle feuille et le volet des champs"),
      (35,44,"5. Région dans Lignes, Prime dans Valeurs"),(44,99,"6. Total général : 10 900 €")]
CAPS_EN=[(0,6.5,"1. The Policies structured table: click a cell"),(6.5,12,"2. Insert tab > PivotTable"),
      (12,26,"3. Table: Policies · New Worksheet · OK"),(26,32,"4. A new sheet and the field list"),
      (32,43,"5. Region in Rows, Premium in Values"),(43,99,"6. Grand Total: €10,900")]
ENTETE={"fr":"PRISE RÉELLE · MICROSOFT EXCEL","en":"REAL TAKE · MICROSOFT EXCEL"}[LANGUE]
if LANGUE=="en": CAPS=CAPS_EN
ease=lambda u:u*u*(3-2*u)
def cam(t):
    for i,(a,b,r) in enumerate(CAMS):
        if a<=t<=b: return r
        if i+1<len(CAMS) and b<t<CAMS[i+1][0]:
            u=ease((t-b)/(CAMS[i+1][0]-b)); r2=CAMS[i+1][2]
            return tuple(x+(y-x)*u for x,y in zip(r,r2))
    return CAMS[-1][2]
F=lambda s,n:ImageFont.truetype(f"/usr/share/fonts/opentype/inter/{n}",s)
fB,fS=F(40,"Inter-Bold.otf"),F(26,"Inter-SemiBold.otf")
over={}
def calque(txt):
    if txt in over: return over[txt]
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    # zone vide de la grille (ni menus, ni cellules utilisées, ni boîte de dialogue, ni volet des champs)
    cx, y = 640, 790
    tw=d.textlength(txt,font=fB); x=cx-tw/2
    d.rounded_rectangle((x-36,y-52,x+tw+36,y+70),18,fill=(11,29,51,235))
    d.text((x,y-40),ENTETE,font=fS,fill=(242,183,5)); d.text((x,y+4),txt,font=fB,fill="white")
    over[txt]=im; return im
dec=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
     "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",f"prise-tcd-{LANGUE}.mp4"],stdin=subprocess.PIPE)
i=0
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    t=i/FPS; x0,y0,x1,y1=cam(t)
    fr=Image.frombuffer("RGB",(W,H),b).crop((round(x0),round(y0),round(x1),round(y1))).resize((W,H),Image.BICUBIC)
    txt=next(c for a,bb,c in CAPS if a<=t<bb)
    fr.paste(calque(txt),(0,0),calque(txt))
    enc.stdin.write(fr.tobytes()); i+=1
enc.stdin.close(); enc.wait(); print(i,"images")
