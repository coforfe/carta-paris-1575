"""Alinea la cifra de la carta del 3 (parte NO reservada) con la transcripción de la época y propone valores.
Cada signo vale una cadena de letras; se repite: alinear con los valores actuales, volver a contar. Uso: python3 -I analisis/alinear.py ."""
import sys, re, math, json, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
R=Path(sys.argv[1]).resolve()
V='1'  # versión de la transcripción
def norma(t):
    t=re.sub(r'\[\?\]','',t).lower().replace('ç','c'); t=re.sub(r'v\. alta','vuestraalteza',t); t=t.replace('u ','ü ') if False else t
    t=''.join(c for c in unicodedata.normalize('NFD',t) if c.isalnum())
    return t.replace('v','u').replace('y','i').replace('h','')
def signos(n, reserva=False):
    out=[]; dentro=True
    for l in open(R/f'resultados/transcripcion_v{V}_carta{n}.txt'):
        if 'reserva ---' in l: dentro=False; continue
        if l[0]=='#': continue
        if n==3 and dentro==reserva: continue
        ref,cu=re.sub(r'\{.*?\}','',l).split(None,1); ts=[t.rstrip('?') for t in cu.replace('/',' ').split()]
        ts=[t for t in ts if t and t!=',']; out.append((ref,ts))
    return out
def castellano(reserva=False):
    t=open(R/'resultados/f601_transcripcion_epoca.txt').read().split('# --- desde aquí, reserva ---')[1 if reserva else 0]
    return norma(' '.join(l for l in t.split('\n') if not l.startswith('#')))
VOC={"'":'a','+':'e','.':'i','b':'o','s':'u'}
def marca(s):
    m=re.fullmatch(r"(?:\d+|[^\d'+.:^_~-]+?|#)?([+bs]?)[_-]*(['.:^~]?)[_-]*",s)
    if s[0]=='[' or not m or len(s)<2: return None
    a,b=m.group(1),m.group(2)
    return a or b or None
def previa(s,x):
    """probabilidad previa de que el signo s valga x, según la regla «la marca da la vocal»"""
    L=len(x)
    if s[0]=='[': return 0.02*0.75**abs(L-5)
    if L==0: return 0.002
    m=VOC.get(marca(s)) if marca(s) in VOC else None
    ncv=re.fullmatch(r'[^aeiou]{1,3}[aeiou]',x) or re.fullmatch(r'qu[ei]|gu[ei]|[aeiou]',x)
    if m: return (0.05 if x[-1]==m and ncv else 0.0008)*0.5**max(0,L-2)
    return 0.01*0.45**(L-1)
def alinea(S,cortes,T,C,tot,A=3.0,banda=170):
    n,m=len(S),len(T); INF=-1e18; ini=T.find('laqueconesta'); D={ini:0.0}; B=[]
    for i,s in enumerate(S):
        E={}; bt={}; mx=16 if s[0]=='[' else 5; cs,ts=C.get(s,{}),tot.get(s,0)
        for j,v in D.items():
            for L in range(0,mx+1):
                if j+L>m: break
                x=T[j:j+L]; p=math.log((cs.get(x,0)+A*previa(s,x))/(ts+A)); 
                k=j+L
                if v+p>E.get(k,INF): E[k]=v+p; bt[k]=(j,L)
        if i in cortes:                      # final de línea cortado: puede faltar algún signo
            for k in sorted(E):
                for g in range(1,7):
                    if k+g<=m and E[k]-3.5-0.7*g>E.get(k+g,INF): E[k+g]=E[k]-3.5-0.7*g; j,L=bt[k][:2]; bt[k+g]=(j,L,)
        else:
            for k in sorted(E):
                if k+1<=m and E[k]-7>E.get(k+1,INF): E[k+1]=E[k]-7; bt[k+1]=bt[k][:2]
        t=max(E.values()); D={k:v for k,v in E.items() if v>t-45}; B.append(bt)
    k=max(D,key=lambda q:D[q]-0.5*(m-q)); fin=D[k]; path=[]
    for i in range(n-1,-1,-1): j,L=B[i][k]; path.append((S[i],T[j:j+L],T[j+L:k])); k=j
    return fin,path[::-1]
if __name__=='__main__':
    li=signos(3); S=[];cor=set();ref=[]
    for r,ts in li: S+=ts; ref+=[r]*len(ts); cor.add(len(S)-1)
    T=castellano(); print(len(S),'signos;',len(T),'letras')
    # punto de partida: solo la serie ta-te-ti-to-tu y las palabras de la primera línea
    C=defaultdict(Counter)
    for s,x in {"e'":'ta','e+':'te','e.':'ti','eb':'to','es':'tu','b+':'que','9b':'co','2':'n','v+':'es',"4'":'la','x':'i','3+':'me','8b':'do','8+':'de'}.items(): C[s][x]=6
    ant=None
    for it in range(25):
        f,p=alinea(S,cor,T,C,{s:sum(c.values()) for s,c in C.items()})
        C=defaultdict(Counter)
        for s,x,_ in p: C[s][x]+=1
        if ant is not None and abs(f-ant)<1e-6: break
        ant=f
    print('vueltas',it,'puntuación',round(f,1))
    i=0
    for r,ts in li: print(r,' '.join(f'{s}={x}'+(f'({g})' if g else '') for s,x,g in p[i:i+len(ts)])); i+=len(ts)
    json.dump({s:dict(c.most_common()) for s,c in sorted(C.items())},open(R/'resultados/alineacion_1.json','w'),ensure_ascii=False,indent=0)
