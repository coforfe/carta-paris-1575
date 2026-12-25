"""Franjas de unas pocas líneas, a tamaño original, para transcribir. Uso: python3 -I analisis/recortar.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageOps
R=Path(sys.argv[1]).resolve(); O=R/'datos/derivados/franjas'; O.mkdir(exist_ok=True)
# página: imagen, x0, x1, y0, y1, alto de franja, solape
P={'599r':(517,1890,3330,650,2360,345,70),'599v':(518,260,1715,60,2400,345,70),'600r':(518,1790,3310,20,760,370,60),
   '597r':(515,1780,3200,720,2400,345,70),'597v':(516,300,1640,70,1010,345,70)}
for k,(n,x0,x1,y0,y1,h,s) in P.items():
    im=Image.open(R/f'datos/derivados/img{n}.jpeg').convert('L'); y=y0; i=1
    while y<y1-s:
        ImageOps.autocontrast(im.crop((x0,y,x1,min(y+h,y1))),cutoff=1).save(O/f'{k}_{i:02d}.png'); y+=h-s; i+=1
    print(k,i-1)
