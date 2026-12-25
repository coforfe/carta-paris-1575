"""Escribe la lectura con la tabla. Uso: python3 -I analisis/leer.py . 3|3r|2 [v2]"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'analisis'))
import alinear
from alinear import signos
q=sys.argv[2]
if len(sys.argv)>3: from tabla_1575_v2 import valor; alinear.V='2'
else: from tabla_1575 import valor
for r,ts in signos(int(q[0]),q.endswith('r')): print(r,' '.join(valor(s) or '·' for s in ts))
