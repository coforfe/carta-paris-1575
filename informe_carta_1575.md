# Carta de París de 1575: informe

## Idea general

La carta del 2 de octubre de 1575 está en cifra y no tiene descifrado a la vista. La del día siguiente, del mismo autor y al mismo destinatario, conserva la
transcripción de la época. Se ha sacado la clave de una parte de esa segunda carta, se ha comprobado en otra parte apartada, y con ella se ha leído la primera.

## El sistema (comprobado en la parte reservada)

| Elemento | Valor | Ejemplo |
|:---:|:---:|:---:|
| Signo base solo | una consonante | `e` = t, `d` = s, `9` = c, `4` = l |
| Marca sobre la base o detrás | la vocal: `'` a, `+` e, `.` i, `b` o, `s` u | `e'` ta, `e+` te, `e.` ti, `eb` to, `es` tu |
| Trazo que cruza el signo | añade una r | `e-'` = tra |
| Subrayado o palo cruzado por debajo | añade una l | `n_'` = bla |
| Dos puntos encima | signo nulo: no vale nada | `8:` |
| Otras series | consonante, vocal y consonante | `#'` = par, `D'` = car |
| Número con raya encima | palabra entera | `[72]` = duque |

## Pruebas

### Prueba 1 · ¿Lee la clave la parte reservada? (2026-12-25)

- **Scripts:** `analisis/alinear.py`, `analisis/tabla_1575.py`, `analisis/prueba_reserva.py`
- **Semilla:** 20290001
- **Orden:** `python3 -I analisis/prueba_reserva.py . comprobar`
- **Resultados:** `resultados/prueba1_reserva_comprobar.json`
- **Predicción sellada:** `resultados/prueba1_prediccion.json`, commit local `8bf5a8f`

**Antes de mirar.** Parecido de 0,65 o más, y al menos 0,25 por encima de la mejor de 200 tablas barajadas. Se refutaba por debajo de 0,50.

**Resultado.** Se cumple. La reserva está abierta y gastada.

| Texto | Parecido con la clave | Mejor de 200 barajadas |
|:---|:---:|:---:|
| Usado para sacar la clave (calibración) | 0,80 | 0,28 |
| **Reservado** | **0,84** | **0,28** |

**Límite.** Quien hizo la tabla ya había copiado el castellano de la reserva (está en la misma página), aunque no lo usó ni lo alineó. El parecido no llega a 1 por los
márgenes cortados, los errores de lectura de signos y las libertades del copista de 1575. La carta del 2 no tiene texto antiguo con que cotejarla: su apoyo es que la
misma clave da en ella castellano seguido.

## Estado

- **Comprobado:** la clave; que la carta del 2 usa el mismo sistema (93,5 % de sus signos están en la del 3).
- **Inferido:** los trozos entre corchetes de `lectura_provisional.md`.
- **Correcciones vistas después de sellar** (van en una tabla v2, no en la sellada): `tt+` = er, no «te»; la serie de `D` son dos signos, uno car/cor y otro cha/che/cho; `v-`
  es s?s (sos, sus, sas); hay un signo parecido a una «v» abierta o a `o-'` que vale das/dos y se ha confundido con otros; `6.s` = gui.
- **Falta:** repasar los signos; leer `mo`, `[20o]`, `mu`, `uf`, `40`, `27`, `[41^]`, `[48]`, `[57]`, `[57^]`, `[64]`, `[67^]`, `[89o]`; revisión por una persona experta.
