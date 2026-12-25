"""Clave de la carta de Zúñiga, sacada SOLO de la parte no reservada de la carta del 3 de octubre de 1575 (alinear.py y lectura de su resultado).
Regla: signo base = consonante; marca = vocal ( ' a · + e · . i · b o · s u ); sin marca, la consonante sola.
Trazo cruzado (-) añade r; subrayado (_) añade l; dos puntos encima (:) = signo nulo."""
import re
VOC={"'":'a','^':'a','+':'e','.':'i','b':'o','s':'u'}
BASE={'e':'t','d':'s','9':'c','8':'d','3':'m','4':'l','2':'n','c':'r','a':'p','n':'b','f':'v','b':'qu','H':'z','6':'g','s':'h','h':'y','E':'j','7':'f',
      '16':'ll','18':'ñ','19':'rr','20':'ss','g':'x','14':'v'}
# series con consonante detrás de la vocal: (delante, detrás)
CERR={'#':('p','r'),'p_':('l','s'),'p_-':('l','r'),'w':('d','r'),'D':('c','r'),'q_':('r','s'),'q':('r','s'),'t2':('n','s'),'u':('p','s'),
      'o':('','n'),'v':('','s'),'Y':('','l')}
FIJOS={'o-':'a','o':'?','x':'y','13':'o','i':'zi','r':'e','G':'z','go':'qual','mi':'rey','te':'señoria','ta':'señor','14':'u','49':'assi','ub~':'pos','9_.':'cri',
       "o-'":'an',"b's":'qua','[58]':'dicho',"[58']":'dicha','[72]':'duque','[54^]':'genova','[12]':'como','[81o]':'para','[82o]':'paraque','[83o]':'parte','[45o]':'muy',
       '[25s]':'25','[27s]':'27','[28s]':'28','[8s]':'8','tt+':'te','10.':'','Zo':'sumagestad','40.':'armada','o.':'is'}
def valor(s):
    if s in FIJOS: return FIJOS[s]
    if s[0]=='[': return '¿'+s+'?'
    if ':' in s: return ''
    m=re.fullmatch(r"(1[4689]|20|t2|\d|[A-Za-z#])([-_]*)([+bs]?)([-_]*)(['.^~]?)",s)
    if not m: return '¿'+s+'?'
    b,t=m.group(1),m.group(2)+m.group(4); suf=m.group(3) or m.group(5); v=VOC.get(suf,'')
    for k in (b+'_-' if '_' in t and '-' in t else None, b+'_' if '_' in t else None, b):
        if k in CERR:
            a,z=CERR[k]; 
            if '-' in t and k==b and b=='#': return 'pr'+v
            return a+v+z
    if b not in BASE: return '¿'+s+'?'
    c=BASE[b]+('r' if '-' in t else '')+('l' if '_' in t else '')
    return c+v
