"""Figuras de la página, a partir de las fotos de la BNE. Uso: python3 -I analisis/figuras_1575.py ."""
import sys, io, pathlib, pymupdf
from PIL import Image, ImageDraw, ImageFont
R=pathlib.Path(sys.argv[1]); out=R/'docs/img'; out.mkdir(parents=True,exist_ok=True)
F=lambda t: ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf',t)
def pagina(n):
    d=pymupdf.open(R/f'datos/raw/bne_mss783_img{n}.pdf'); return Image.open(io.BytesIO(d.extract_image(d[0].get_images()[0][0])['image'])).convert('RGB')
def linea(n,caja,valores,k=2):
    c=pagina(n).crop(caja); c=c.resize((c.width*k,c.height*k),Image.LANCZOS); S=Image.new('RGB',(c.width,c.height+56),'white'); S.paste(c,(0,0)); d=ImageDraw.Draw(S)
    for x,v in valores: d.text((x*k,c.height+26),v,fill=(190,20,20),font=F(30),anchor='mm')
    return S
def junta(nombre,*fs):
    W=max(f.width for f in fs); S=Image.new('RGB',(W,sum(f.height for f in fs)+12*(len(fs)-1)),'white'); y=0
    for f in fs: S.paste(f,(0,y)); y+=f.height+12
    S.save(out/nombre,quality=88); print(nombre,S.size)
junta('reyna_madre.jpg',linea(516,(320,68,1060,158),[(37,'co'),(82,'n'),(137,'mu'),(197,'cho'),(285,'cu'),(337,'y'),(380,'da'),(432,'do'),(525,'que'),(580,'la'),(632,'reyna'),(695,'madre')]))
junta('sin_que_el_duque.jpg',linea(515,(2745,882,3180,936),[(15,'sa'),(55,'ve'),(86,'r'),(105,'na'),(162,'si'),(200,'n'),(233,'que'),(278,'el'),(330,'duque'),(392,'de')],3))
p=pagina(519).crop((1820,835,2420,925)); 
junta('sobre_este_particular.jpg',linea(517,(1920,1412,2645,1500),[(27,'que'),(100,'so'),(175,'bre'),(240,'es'),(295,'to'),(370,'par'),(425,'ti'),(485,'cu'),(550,'lar'),(610,'me'),(652,'n'),(695,'te')]),p.resize((p.width*2,p.height*2),Image.LANCZOS))
a=pagina(515).crop((1700,690,3240,1330)); d=ImageDraw.Draw(a); d.rectangle((165,120,1500,385),outline=(200,20,20),width=4); a.save(out/'de_claro_a_cifra.jpg',quality=85); print(a.size)
