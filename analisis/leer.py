"""Escribe la lectura con la tabla. Uso: python3 -I analisis/leer.py . 3|3r|2"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'analisis'))
from alinear import signos
from tabla_1575 import valor
q=sys.argv[2]
for r,ts in signos(int(q[0]),q.endswith('r')): print(r,' '.join(valor(s) or '·' for s in ts))
