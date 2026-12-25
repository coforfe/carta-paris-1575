"""Tabla v2, de edición. La sellada y comprobada es tabla_1575.py; aquí se añade lo visto después.
EPOCA: lo confirma la transcripción del f. 601. SENTIDO: solo por el contexto de la carta del 2 y por el orden alfabético de las palabras numeradas."""
import tabla_1575 as t
EPOCA={'tt+':'er',"U'":'das','Ub':'dos',"M'":'mas',"C'":'cha','C+':'che','Cb':'cho','Kb':'cos','EB':'tambien','af':'turco','45':'armada','53':'aunque','ar':'vuestraalteza','A':''}
SENTIDO={'v-b':'sos','v-s':'sus',"v-'":'sas','v-+':'ses','mo':'reyna','mu':'reyno','[20o]':'madre','40':'aqui','25':'agora','27':'alemania','[41^]':'francia','[48]':'daño',
 '[57]':'despues','[57^]':'hay','[64]':'dios','[67^]':'hazia','[89o]':'pero','6.s':'gui',"T'":'ar','Tb':'or','Mb':'mos','M+-':'mer','49+':'assi','uf':'venecia'}
DUDOSO={'[57]','[57^]','[89o]','25','49+','uf','M+-'}
def valor(s):
    if s in EPOCA: return EPOCA[s]
    if s in SENTIDO: return SENTIDO[s]+('(?)' if s in DUDOSO else '')
    return t.valor(s)
