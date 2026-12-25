"""Medias franjas a doble tamaño para repasar. Uso: python3 -I analisis/ampliar.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageOps
R=Path(sys.argv[1]).resolve(); O=R/'datos/derivados/repaso'; O.mkdir(exist_ok=True)
P={'597r':(515,1780,3200,720,2260,300,30),'597v':(516,280,1640,60,950,300,30)}
for k,(n,x0,x1,y0,y1,h,s) in P.items():
    im=Image.open(R/f'datos/derivados/img{n}.jpeg').convert('L'); y=y0;i=1; m=(x0+x1)//2
    while y<y1-s:
        for l,(a,b) in {'a':(x0,m+30),'b':(m-30,x1)}.items():
            c=ImageOps.autocontrast(im.crop((a,y,b,min(y+h,y1))),cutoff=1); c.resize((c.width*2,c.height*2),3).save(O/f'{k}_{i}{l}.png')
        y+=h-s;i+=1
    print(k,i-1)
