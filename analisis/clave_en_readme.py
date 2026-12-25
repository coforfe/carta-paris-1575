"""Escribe en los dos README la tabla de la clave y el texto de la lectura, entre sus marcas <!-- … -->. Uso: python3 -I analisis/clave_en_readme.py .
Los signos de las tablas salen de las transcripciones v2 y sus valores de tabla_1575_v2.py: no se corrigen a mano."""
import sys,re
from pathlib import Path
from collections import Counter
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
import alinear; alinear.V='2'
import tabla_1575_v2 as T, tabla_1575 as S
N=Counter(s for li in (alinear.signos(2),alinear.signos(3),alinear.signos(3,True)) for _,ts in li for s in ts)
val=lambda s:T.valor(s).replace('(?)','')
def fila(pre,post=''):
    c=[]
    for v in 'aeiou':
        obj={pre+v+post}
        if pre=='qu' and v=='u': obj=set()
        c.append(sorted([s for s in N if val(s) in obj and s[0]!='[' and s not in ('go','te','ta','o-')],key=lambda s:-N[s]))
    solo=sorted([s for s in N if pre and val(s)==pre and not post and s[0]!='['],key=lambda s:-N[s])
    return c,solo
def celda(l): return ' '.join(f'`{s}`'+('\\*' if s in T.SENTIDO else '')+(' (?)' if s in T.DUDOSO else '') for s in l[:3]) or '·'
def tabla(filas,cab):
    out=[cab,'|'+':---:|'*7]
    for pre,post in filas:
        c,solo=fila(pre,post); 
        if any(c): out.append(f"| **{pre}{'·' if post else ''}{post}** | "+' | '.join(celda(x) for x in c)+f" | {celda(solo)} |")
    return '\n'.join(out)
SIMPLE=[(x,'') for x in ('b','c','ch','d','f','g','h','j','l','ll','m','n','ñ','p','qu','r','rr','s','ss','t','v','x','y','z')]
DOBLE=[(x,'') for x in ('bl','br','cl','cr','dr','fl','fr','pl','pr','tr','vr')]
CERR=[('','l'),('','n'),('','r'),('','s'),('c','r'),('d','r'),('d','s'),('l','r'),('l','s'),('m','r'),('m','s'),('n','s'),('p','r'),('r','s'),('s','s')]
SER={'es':[('Número sin raya','raya'),('Raya encima','r'),('Raya y un 2','2'),('Raya y una o','o'),('Raya y un acento',"'")],'en':[('Bare number',''),('Bar above','r'),('Bar and a 2','2'),('Bar and an o','o'),('Bar and an accent',"'")]}
EN={'como':'like, as','dicho':'the said','dicha':'the said (f.)','duque':'duke','genova':'Genoa','muy':'very','para':'for, to','paraque':'so that','parte':'part','armada':'fleet','assi':'thus','aunque':'although','agora':'now','alemania':'Germany',
'aqui':'here','daño':'harm','despues':'afterwards','dios':'God','francia':'France','hay':'there is','hazia':'towards','madre':'mother','pero':'but'}
def palabras(lang):
    G={0:[],1:[],2:[],3:[],4:[]}
    for s in ('25','27','40','45','49','53','[12]','[48]','[57]','[58]','[64]','[72]','[41^]','[54^]','[57^]','[67^]','[20o]','[45o]','[81o]','[82o]','[83o]','[89o]',"[58']"):
        g=0 if s[0]!='[' else {'^':2,'o':3,"'":4}.get(s[-2],1); w=val(s).replace('paraque','para que'); w=w.capitalize() if val(s) in('genova','francia','alemania','dios') else w
        m='(?)' if s in T.DUDOSO else ''; d='*' if s in T.SENTIDO else ''
        G[g].append(f"{re.sub('[^0-9]','',s)} {d}{w}{d}"+(f" ({EN[val(s)]})" if lang=='en' else '')+(' '+m if m else ''))
    return '\n'.join(f"| {SER[lang][g][0]} | {' · '.join(G[g])} |" for g in G)
def bloque(lang):
    es=lang=='es'
    return f'''## {"La clave y el sistema de cifrado" if es else "The key and the cipher system"}

{"**Qué sistema es.** Una cifra **silábica regular con nulos y nomenclátor**, manual, de las que usaban las embajadas españolas. Casi todos los signos son una sílaba. *Nulos* son signos que no valen nada, puestos para despistar. El *nomenclátor* es la lista de palabras con signo propio." if es else "**What system it is.** A **regular syllabic cipher with nulls and a nomenclator**, done by hand, of the kind Spanish embassies used. Almost every sign is a syllable. *Nulls* are signs that stand for nothing, put there to mislead. The *nomenclator* is the list of words with a sign of their own."}

{"**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** comparando la carta del 3 de octubre con su transcripción de la época." if es else "**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** by comparing the letter of 3 October with its period transcription."}

![{"Arriba, doce signos de la carta del 3 de octubre con su valor debajo: que so bre es to par ti cu lar me n te. Abajo, la transcripción de la época: particularmente a passado" if es else "Above, twelve signs from the letter of 3 October with their values below: que so bre es to par ti cu lar me n te. Below, the period transcription: particularmente a passado"}](docs/img/sobre_este_particular.jpg)

*{"Carta del 3 de octubre, f. 599r, línea 12, y debajo la transcripción hecha en 1575 (f. 601r). En rojo, lo que vale cada signo. El copista de la época no copió «sobre esto». Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con los valores añadidos." if es else "Letter of 3 October, f. 599r, line 12, and below it the transcription made in 1575 (f. 601r). In red, the value of each sign. The period copyist left out “sobre esto” (about this). Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the values added."}*

**{"1. La regla: el signo da la consonante y la marca da la vocal." if es else "1. The rule: the sign gives the consonant and the mark gives the vowel."}**

| {"Marca" if es else "Mark"} | {"Se escribe aquí" if es else "Written here as"} | {"Añade" if es else "Adds"} | {"Ejemplo con la t" if es else "Example with t"} |
|:---:|:---:|:---:|:---:|
| {"Acento encima" if es else "Accent above"} | `'` | a | `e'` = ta |
| {"Cruz detrás" if es else "Cross after"} | `+` | e | `e+` = te |
| {"Punto encima" if es else "Dot above"} | `.` | i | `e.` = ti |
| {"Una b detrás" if es else "A b after"} | `b` | o | `eb` = to |
| {"Cola larga detrás" if es else "Long tail after"} | `s` | u | `es` = tu |
| {"Sin marca" if es else "No mark"} | | {"nada" if es else "nothing"} | {"la consonante sola" if es else "the consonant alone"} |
| {"Raya que cruza el signo" if es else "Stroke across the sign"} | `-` | r | `e-'` = tra |
| {"Raya por debajo" if es else "Stroke below"} | `_` | l | `n_'` = bla |
| {"Dos puntos encima" if es else "Two dots above"} | `:` | {"signo nulo" if es else "null sign"} | `8:` = {"nada" if es else "nothing"} |

**{"2. Consonante y vocal." if es else "2. Consonant and vowel."}** {"Solo se ponen los signos vistos en las dos cartas; «·» quiere decir que no ha salido." if es else "Only signs seen in the two letters are shown; “·” means it has not turned up."}

{tabla(SIMPLE,"| "+("Valor" if es else "Value")+" | a | e | i | o | u | "+("sola" if es else "alone")+" |")}

**{"3. Grupos con r y con l." if es else "3. Groups with r and l."}**

{tabla(DOBLE,"| "+("Valor" if es else "Value")+" | a | e | i | o | u | "+("solo" if es else "alone")+" |")}

**{"4. Sílabas acabadas en consonante." if es else "4. Syllables ending in a consonant."}** {"El punto marca el sitio de la vocal: «p·r» es par, per, por." if es else "The dot marks the place of the vowel: “p·r” is par, per, por."} {"El asterisco marca los valores deducidos por el sentido." if es else "The asterisk marks values deduced from the sense."}

{tabla(CERR,"| "+("Valor" if es else "Value")+" | a | e | i | o | u | "+("sola" if es else "alone")+" |")}

**{"5. Letras y palabras con signo propio." if es else "5. Letters and words with a sign of their own."}** `o-` = a · `r` = e · `13` = o · `14` = u · `x` = y · `i` = zi · `b'` = qua · `6.s` = gui\\* · `G` = z · `mi` = rey{"" if es else " (king)"} · `mo` = *reyna*{"" if es else " (queen)"} · `mu` = *reyno*{"" if es else " (kingdom)"} · `go` = qual{"" if es else " (which)"} · `te` = señoria{"" if es else " (Signoria)"} · `ta` = señor{"" if es else " (lord)"} · `Zo` = {"su magestad" if es else "su magestad (His Majesty)"} · `ar` = {"vuestra Alteza" if es else "vuestra Alteza (Your Highness)"} · `af` = Turco{"" if es else " (the Turk)"} · `EB` = tambien{"" if es else " (also)"} · `uf` = *Venecia*{"" if es else " (Venice)"} (?).

**{"6. Palabras escritas con un número." if es else "6. Words written as a number."}** {"Dentro de cada serie van por orden alfabético. En cursiva, las deducidas por el sentido y por ese orden; las demás las da la transcripción de la época." if es else "Within each series they run in Spanish alphabetical order. In italics, those deduced from the sense and from that order; the others are given by the period transcription."}

| {"Serie" if es else "Series"} | {"Número y palabra" if es else "Number and word"} |
|:---:|:---|
{palabras(lang)}

{"**Cuánta seguridad hay.** De los 825 signos de la carta del 2 de octubre, 786 (95 %) tienen un valor que sale de la regla o de la transcripción de la época; 30 (4 %) se deducen del sentido y del orden, y 9 (1 %) son dudosos o no se leen. Eso mide la clave, no los errores al mirar cada signo." if es else "**How certain it is.** Of the 825 signs in the letter of 2 October, 786 (95%) have a value that follows from the rule or from the period transcription; 30 (4%) are deduced from sense and order, and 9 (1%) are doubtful or unread. That measures the key, not the mistakes made when looking at each sign."}
'''
def texto(lang):
    """La lectura de los dos archivos lectura_carta_1575*.md, párrafo a párrafo, en dos columnas."""
    pr=[]
    for f,a in (('lectura_carta_1575.md','## Texto'),('lectura_carta_1575.en.md','## Text')):
        t=(R/f).read_text().split(a+'\n')[1].split('\n## ')[0]; pr.append([' '.join(x.split()) for x in t.split('\n\n') if x.strip()])
    assert len(pr[0])==len(pr[1])
    return '| '+('Español | Inglés' if lang=='es' else 'Spanish | English')+' |\n|:---|:---|\n'+'\n'.join(f'| {a} | {b} |' for a,b in zip(*pr))
if __name__=='__main__':
    for lang,f in (('es','README.es.md'),('en','README.md')):
        p=R/f; t=p.read_text(); a,b='<!-- clave -->','<!-- /clave -->'; assert t.count(a)==t.count(b)==1
        t=t[:t.index(a)+len(a)]+'\n'+bloque(lang)+'\n'+t[t.index(b):]
        a,b='<!-- texto -->','<!-- /texto -->'; assert t.count(a)==t.count(b)==1
        p.write_text(t[:t.index(a)+len(a)]+'\n'+texto(lang)+'\n\n'+t[t.index(b):]); print(f,'clave y texto escritos')
