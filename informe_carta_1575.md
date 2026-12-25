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
- **Predicción sellada:** `resultados/prueba1_prediccion.json`, commit `8bf5a8f`

**Antes de mirar.** Parecido de 0,65 o más, y al menos 0,25 por encima de la mejor de 200 tablas barajadas. Se refutaba por debajo de 0,50.

**Resultado.** Se cumple. La reserva está abierta y gastada.

| Texto | Parecido con la clave | Mejor de 200 barajadas |
|:---|:---:|:---:|
| Usado para sacar la clave (calibración) | 0,80 | 0,28 |
| **Reservado** | **0,84** | **0,28** |

**Límite.** Quien hizo la tabla ya había copiado el castellano de la reserva (está en la misma página), aunque no lo usó ni lo alineó. El parecido no llega a 1 por los
márgenes cortados, los errores de lectura de signos y las libertades del copista de 1575. La carta del 2 no tiene texto antiguo con que cotejarla: su apoyo es que la
misma clave da en ella castellano seguido.

## Repaso y tabla v2 (2026-12-25)

Hecho con la clave a la vista: es edición, no una prueba nueva. La v1 de la transcripción y la tabla sellada no se han tocado.

- **Tres signos que se confundían (comprobado en la carta del 3, con el texto de la época):** «o» con raya a la derecha = an («Juan», «andamientos»); «o» abierta por arriba = das, dos
  («prestadas», «todos los»); «o» sin raya = mas («ni mas ni menos»). Igual con la D: con trazo cruzado, car; sin él, cha, che, cho («muchas», «anoche»).
- **Las palabras numeradas van por orden alfabético.** Con las once cuyo valor da el texto de la época no hay ninguna excepción:

| Serie | Conocidas por el texto de la época | Deducidas después |
|:---|:---|:---|
| Número sin raya | 45 armada, 49 assi, 53 aunque | 25 agora (?), 27 Alemania, 40 aqui |
| Raya encima | 12 como, 58 dicho, 72 duque | 48 daño, 57 despues (?), 64 Dios |
| Raya y un 2 | 54 Genova | 41 Francia, 57 hay (?), 67 hazia |
| Raya y una o | 45 muy, 81 para, 82 para que, 83 parte | 20 madre, 89 pero (?) |

- **Rey, Reyna, reyno** son `mi`, `mo`, `mu`. La primera la da el texto de la época; las otras dos, el sentido.
- **Control:** la tabla v2 da 0,86 de parecido en la parte que fue reserva (la sellada, 0,84). No es prueba independiente: ese texto ya estaba visto.
- **89 = «pero» tiene un problema:** en la carta del 3 el copista de la época puso ahí «y», no «pero».

## Estado

- **Comprobado:** la clave, y que la carta del 2 usa el mismo sistema (93,5 % de sus signos están en la del 3).
- **Inferido:** lo que va en cursiva o entre corchetes en `lectura_carta_1575.md`.
- **Dudoso:** `[57]`, `[57^]`, `[89o]`, `25`, `49+`, `uf` (¿Venecia?), `M+-`.
- **Falta:** una segunda lectura independiente de los signos y la revisión de una persona experta. No se ha encontrado ninguna lectura anterior (apartado siguiente).

## Lecturas anteriores (buscadas el 2026-12-25)

- **Comprobado:** ninguna de las dos cartas está en los dos volúmenes de A. Pacini, *Fonti spagnole sulla crisi genovese del 1575-1576* (2020). Se buscó en los encabezados, por
  fecha y por las palabras de su comienzo. Control: la carta de Zúñiga del 13 de agosto de 1575 sí sale.
- **Inferido:** tampoco está en la *Colección de documentos inéditos*, tomo 28: el buscador de archive.org no la da, pero ese buscador falla a veces.
- **NO VERIFICADO:** otras ediciones y los archivos. Por eso se dice «no hemos encontrado ninguna», no «es inédita».

## Autor, fecha y destinatario

- **Comprobado:** la hoja lleva la firma de don Diego de Çúñiga y la fecha, 2 de octubre de 1575.
- **Inferido:** «Vuestra Alteza» es don Juan de Austria, por el tomo en que está la carta. «París» queda tapado por el margen.
