"""Transcripción v2: aplica a la v1 (que no cambia) las correcciones del repaso del 2026-12-25. Uso: python3 -I analisis/transcripcion_v2.py .
Signos nuevos, que la v1 confundía: U = o abierta por arriba (das, dos) · M = o sin raya a la derecha (mas, mos) · C = D sin trazo cruzado (cha, che, cho) ·
K = D de imprenta (cos) · T = cruz sola (ar, or) · EB = e y b separadas (también)."""
import sys
from pathlib import Path
R=Path(sys.argv[1]).resolve()
CAMBIOS={3:{
'599r.5':[("9_. a. cb #b","9-. a eb #b")],'599r.8':[("A vb","A Ub")],'599r.9':[("e' o-' 10.","e' U' 10.")],'599r.11':[("d' Db","d' Kb")],'599r.16':[("Y' D' 2","Y' C' 2")],
'599r.23':[("d. Db","d. Cb")],'599v.11':[("x eb 4'","x EB 4'")],'599v.14':[("Y+ as 6.","Y+ af 6:"),("ds 40.?","ds 45")],'599v.17':[("2 eb b+","2 EB b+")],
'599v.19':[("9' o-' b+","9' U' b+")],'599v.20':[("eb o-'","eb U'")],'599v.27':[("3s D'?","3s C'")],'599v.30':[("b+ s3","b+ 53")],
'600r.3':[("ar?","ar")],'600r.4':[("2b D+","2b C+"),("D^ 4","C' 4")],'600r.5':[("Db o-","Cb o-"),("2. o' 2.","2. M' 2.")],'600r.6':[("eb vb","eb Ub")]},
2:{'597r.2':[("p_b vb","p_b Ub")],'597r.3':[("2' d: 2","2' d. 2")],'597r.4':[("x 2s 2:","x 25 2:")],'597r.5':[("d: p+","d. p_+")],'597r.8':[("3' D' 3.","3' C' 3.")],'597r.9':[("vb 4+","Ub 4+")],
'597r.10':[("a-. o-/","a-. M+-/")],'597r.11':[("eb vb p_b","eb Ub p_b"),("ds q+ a+.","ds q_+ a+"),],'597r.12':[("c. D' 4","c. C' 4")],'597r.13':[("8+ t' o'","8+ T' M'")],
'597r.14':[("Y' D' 2","Y' C' 2")],'597r.15':[("8+ q+ ob 8+ D'","8+ q_+ Mb 8+ C'"),("x ob 8+","x Mb 8+"),("a+ Db","a+ Cb")],'597r.16':[("13 Hb","13 Tb"),("o-' 4.'","o-' 4:")],
'597r.18':[("vb 9'","Ub 9'"),("16+ qb","16+ q_b")],'597v.1':[("3s Db","3s Cb")],'597v.3':[("d: o-","d. o-")],'597v.8':[("s+ D'","s+ C'")],
'597v.10':[("8+ o' b+","8+ M' b+")],'597v.11':[("ab o+- o+","ab M+- o+")]}}
for n,c in CAMBIOS.items():
    out=[]; pend=set(c)
    for l in open(R/f'resultados/transcripcion_v1_carta{n}.txt'):
        k=l.split(' ',1)[0]
        for a,b in c.get(k,[]):
            assert l.count(a)==1,(k,a,l); l=l.replace(a,b); pend.discard(k)
        out.append(l)
    assert not pend,pend
    out[0]=out[0].replace('Lector: Claude, sin clave.','Lector: Claude. v2: correcciones de analisis/transcripcion_v2.py, hechas ya con la clave a la vista.')
    (R/f'resultados/transcripcion_v2_carta{n}.txt').write_text(''.join(out)); print(n,sum(map(len,c.values())),'cambios')
