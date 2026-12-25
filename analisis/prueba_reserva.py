"""Prueba 1. ¿La tabla cerrada lee la parte reservada? Uso: python3 -I analisis/prueba_reserva.py . calibrar|comprobar
Medida: parecido (1 - distancia de edición / longitud mayor) entre lo que da la tabla y la transcripción de la época.
Control negativo: 200 tablas con los valores barajados entre los signos. Control positivo: la parte usada para sacar la clave."""
import sys,random,json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
from alinear import signos,castellano,norma
from tabla_1575 import valor
SEED=20290001
def dist(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def par(a,b): return 1-dist(a,b)/max(len(a),len(b))
def lee(li,f=valor): return norma(' '.join(f(s) for _,ts in li for s in ts))
def mide(reserva):
    li=signos(3,reserva); T=castellano(reserva); 
    if not reserva: li=li[:12]; T=T[T.find('laqueconesta'):][:len(lee(li))]
    real=par(lee(li),T); tipos=sorted({s for _,ts in signos(3,False)+signos(3,True) for s in ts}); rng=random.Random(SEED); neg=[]
    for _ in range(200):
        v=[valor(s) for s in tipos]; rng.shuffle(v); neg.append(lee(li,dict(zip(tipos,v)).get))
    with ProcessPoolExecutor(4) as ex: neg=list(ex.map(par,neg,[T]*200,chunksize=10))
    return dict(parecido=round(real,3),letras=len(T),barajadas_max=round(max(neg),3),barajadas_media=round(sum(neg)/200,3))
if __name__=='__main__':
    f=sys.argv[2]; r=mide(f=='comprobar'); print(f,r)
    json.dump(r,open(R/f'resultados/prueba1_reserva_{f}.json','w'),indent=1)
