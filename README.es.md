# La carta de París de 1575: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1524-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1575-paris).

> **Estado: la clave está encontrada y la carta se lee de corrido.** Se sacó de otra carta del mismo autor, que conserva una transcripción de la época, y se comprobó en un trozo guardado aparte. Quedan siete signos dudosos y lo que tapa el margen. Falta que la revise una persona experta. [Aquí está la lectura](lectura_carta_1575.md).

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dice](#qué-dice-la-carta-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 25 de diciembre de 2026, tras la prueba 1 y el repaso de los signos.*

El 2 de octubre de 1575 Diego de Zúñiga, embajador de Felipe II en Francia, escribió a don Juan de Austria una carta casi toda en cifra. Se conserva en la Biblioteca Nacional de España (Mss/783, f. 597r-v). Hemos buscado lecturas anteriores y no hemos encontrado ninguna, sin agotar la búsqueda; no se ha mirado en archivos.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a esos textos del siglo XVI.

![Página de la carta: una línea en castellano y, debajo, dentro de un recuadro rojo, cuatro líneas de letras, números y signos](docs/img/de_claro_a_cifra.jpg)

*Folio 597r. Empieza en claro, «A los 26 del passado escrivi a V. Alteza», y sigue en cifra. El recuadro marca cuatro líneas: los dos mil caballos y el paso de Saverna. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con la marca añadida.*

### Lo que sabemos

- **De qué trata.** Un ejército entra en Francia desde Alemania; la reina madre negocia con su hijo, el duque de Alençon, y Zúñiga teme que el acuerdo perjudique a Felipe II. Al final habla de Génova.
- **El sistema es muy regular:** el signo da la consonante y una marca da la vocal. Hay además signos nulos y palabras escritas con un número.
- **La clave funciona en texto que no se usó para hacerla.** En el trozo reservado de la carta del 3 de octubre, lo leído se parece un 84 % a la transcripción de la época. Se pedía el 65 %, y la mejor de 200 claves barajadas llegó al 28 % (prueba 1).
- **La carta del 2 usa el mismo sistema.** El 93,5 % de sus signos aparece también en la del 3.
- **La carta del día siguiente la apoya.** Según la transcripción de 1575, el 3 de octubre Zúñiga cuenta que «anoche» salió de la Bastida el mariscal Memoransi y que soltaron a los demás presos por Alençon: justo lo que este pedía en la carta del 2.
- **Las palabras numeradas van por orden alfabético:** 12 *como*, 58 *dicho*, 72 *duque*. Las once que confirma la transcripción de la época lo cumplen.

### Lo que no sabemos

- **Siete signos** tienen un valor dudoso, marcado con «(?)».
- **Lo que tapa el margen interior.** Casi todas las líneas pierden alguna letra al final; lo que ponemos entre [ ] es nuestro.
- **Cuánto falla la transcripción.** La hizo y la repasó el mismo lector, un modelo de Claude.

Es un proyecto hermano de las cartas de Londres de [1687](https://github.com/coforfe/carta-londres-1687) y [1624](https://github.com/coforfe/carta-londres-1624), las [pruebas del manuscrito Voynich](https://github.com/coforfe/voynich-decipherment-tests) y el [Libro Mudo del Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte).

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** Francia vivía su quinta guerra de religión. En septiembre, el duque de Alençon, hermano menor del rey Enrique III, había huido de la corte y se había puesto al frente de los descontentos. Mientras, entraban tropas desde Alemania.

**Qué preocupaba.** Que la reina madre reconciliara a sus hijos con un acuerdo dañino para Felipe II. Con Francia en paz, su rey podría intervenir en Génova, que era vital para España. «El nombre de concierto me da pena, y no pequeña», escribe Zúñiga. La tregua llegó en noviembre.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg"><img src="docs/img/retratos/1573_don_juan_de_austria.jpg" width="110" alt="Retrato de Don Juan de Austria"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Juan_de_Austria">Don Juan de Austria</a></b><br>recibe la carta</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Catarina_de%27_Medici_Uffizi.jpg"><img src="docs/img/retratos/1575_paris_catalina_de_medicis.jpg" width="110" alt="Retrato de Catalina de Médicis"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Catalina_de_M%C3%A9dici">Catalina de Médicis</a></b><br>la reina madre, años antes</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Quesnel_Henry_III_of_France_in_Polish_hat.jpg"><img src="docs/img/retratos/1575_paris_enrique_iii.jpg" width="110" alt="Retrato de Enrique III"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Enrique_III_de_Francia">Enrique III</a></b><br>rey de Francia</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Fd%27Alen%C3%A7on.jpg"><img src="docs/img/retratos/1575_paris_duque_de_alencon.jpg" width="110" alt="Retrato de El duque de Alençon"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Francisco_de_Anjou">El duque de Alençon</a></b><br>el hermano rebelde</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Clouet-montmorencyfran%C3%A7ois.jpg"><img src="docs/img/retratos/1575_paris_mariscal_de_montmorency.jpg" width="110" alt="Retrato de El mariscal de Montmorency"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Francisco_de_Montmorency">El mariscal de Montmorency</a></b><br>preso</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Birague-Ren%C3%A9.jpg"><img src="docs/img/retratos/1575_paris_birague.jpg" width="110" alt="Retrato de Birague"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Ren%C3%A9_de_Birague">Birague</a></b><br>consejero</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Albert-de-Gondi.jpg"><img src="docs/img/retratos/1575_paris_retz.jpg" width="110" alt="Retrato de Retz"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Albert_de_Gondi">Retz</a></b><br>consejero</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Philippe_Hurault_de_Cheverny_-_ch%C3%A2teau_de_Beauregard.jpg"><img src="docs/img/retratos/1575_paris_cheverny.jpg" width="110" alt="Retrato de Cheverny"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philippe_Hurault_de_Cheverny">Cheverny</a></b><br>consejero</sub></td>
</tr>
</table>

- *Escribe:* **Diego de Zúñiga**, embajador de Felipe II en Francia. No es el Zúñiga de la carta de Roma.
- *Recibe:* **[don Juan de Austria](https://es.wikipedia.org/wiki/Juan_de_Austria)**.
- *Se menciona a:* **[Catalina de Médicis](https://es.wikipedia.org/wiki/Catalina_de_M%C3%A9dici)**, la reina madre; el **[duque de Alençon](https://es.wikipedia.org/wiki/Francisco_de_Anjou)**; **[Enrique III](https://es.wikipedia.org/wiki/Enrique_III_de_Francia)**; el **[mariscal de Montmorency](https://es.wikipedia.org/wiki/Francisco_de_Montmorency)**, preso por apoyar a Alençon; y los consejeros que Alençon quiere echar: **[Birague](https://en.wikipedia.org/wiki/Ren%C3%A9_de_Birague)** (en inglés), **[Retz](https://en.wikipedia.org/wiki/Albert_de_Gondi)** (en inglés) y **[Cheverny](https://en.wikipedia.org/wiki/Philippe_Hurault_de_Cheverny)** (en inglés).

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Don Juan de Austria:** Alonso Sánchez Coello, 1567. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg)
- **Catalina de Médicis:** atribuido a Germain Le Mannier, 1547-1559. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Catarina_de%27_Medici_Uffizi.jpg)
- **Enrique III:** atribuido a Étienne Dumonstier, hacia 1580-1586. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Quesnel_Henry_III_of_France_in_Polish_hat.jpg)
- **El duque de Alençon:** anónimo, 1572. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fd%27Alen%C3%A7on.jpg)
- **El mariscal de Montmorency:** escuela de François Clouet, hacia 1557. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Clouet-montmorencyfran%C3%A7ois.jpg)
- **Birague:** anónimo, siglo XVIII. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Birague-Ren%C3%A9.jpg)
- **Retz:** Jean de Court, segunda mitad del siglo XVI. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Albert-de-Gondi.jpg)
- **Cheverny:** anónimo francés, siglo XVII. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Philippe_Hurault_de_Cheverny_-_ch%C3%A2teau_de_Beauregard.jpg)

</details>

<!-- /contexto -->

## Qué dice la carta, en español y en inglés

Se conserva la ortografía de la cifra; la puntuación y las mayúsculas son nuestras. «[ ]» es lo completado por el sentido; «(?)», lo dudoso. En cursiva, palabras escritas con un solo número o signo cuyo valor se ha deducido. El principio («A los 26…») y la despedida («Guarde…») van en claro en el original. Lectura de un modelo de Claude, sin revisión experta.

<!-- texto -->
| Español | Inglés |
|:---|:---|
| A los 26 del passado escrivi a V. Alteza. Lo que *hay* (?) es que los dos mil cavallos que se juntavan en la raya de *Alemania* para en[trar] *aqui* en *Francia* han passado por las montañas de Saverna sin que el duque de […] se lo haya podido estorvar, y *agora* (?) dizen que los anda siguien[do] por ver si les podria hazer algun *daño*. | On the 26th of last month I wrote to Your Highness. What *there is* (?) is that the two thousand horse that were gathering on the border of *Germany* to en[ter] *here* into *France* have crossed the mountains of Saverne without the Duke of […] having been able to prevent it, and *now* (?) they say that he keeps following them to see whether he could do them some *harm*. |
| La *Reyna madre* fue en seguimiento de su hijo el de Alençon *hazia* Bles, y [havien]do el passado la Loyre a vado, por haver sido *aqui* el verano muy se[co], concertaron de verse en una casa [d]este Rey que se llama Cham[bor], dos leguas de la dicha Bles, donde le hablo la dicha *Reyna madre*. | The *Queen Mother* went after her son, the Duke of Alençon, *towards* Blois; and he having crossed the Loire by a ford, because the summer *here* has been very dry, they agreed to meet in a house of this King's called Cham[bord], two leagues from the said Blois, where the said *Queen Mother* spoke with him. |
| Y lo que ha re[sul]tado de la platica es que el de Alençon pide que en primer [lu]gar suelten a todos los que estan presos por su respecto, [al] marichal Memoransi y otros, y assi se dize que los soltaran; que se haga suspension de armas por tres meses para tratar d[el con]cierto; que quiten de cabe este Rey al chanciller Virago, al mari[chal] de Res, Mos. de Chaverñi y Mos. de Gap, que los tiene por sospechosos [en] sus cosas; que le den la villa de Bles o Orleans, donde pue[da] estar seguro entre tanto que se tratare del dicho concierto. El dara por su parte dos cavalleros en rehenes, *assi* (?) que este Rey es co[ntento] (?), y que lo que el propondra *despues* (?) para el dicho concierto seran cosas justas y razonables, que sabe que no se las podran negar. | And what has re[sul]ted from the talk is that Alençon asks that, first of all, all those who are prisoners on his account be released, Marshal Montmorency and others, and so it is said that they will release them; that there be a suspension of arms for three months, to negotiate the [ag]reement; that they remove from this King's side the Chancellor Birague, Marshal Retz, Monsieur de Cheverny and Monsieur de Gap, whom he holds suspect in his affairs; that they give him the town of Blois or Orléans, where he may be safe while the said agreement is being negotiated. He for his part will give two gentlemen as hostages, *so* (?) that this King is con[tent] (?), and that what he will propose *afterwards* (?) for the said agreement will be just and reasonable things, which he knows cannot be refused him. |
| Y h[asta] (?) el nombre de concierto me da pena, y no pequeña; todavia, vi[endo que] lo que el de Alençon pide [es] solamente por prevencion, me da espe[rança] que passaran dias antes que se venga a el. *Pero* (?) con todo esto me [tiene] con mucho cuydado que la *Reyna madre* este tratando este concierto co[n] su hijo, y yo lejos dellos, por no poder entender particularmente si ay algo mezclado en el contra el servicio de su magestad. Y si al[go] me consuela es ver de la manera que esta este Rey, y en lo poco [que] es tenido en su *reyno*. | And e[ven] (?) the name of agreement troubles me, and not a little; yet, see[ing that] what Alençon asks [is] only by way of precaution, it gives me ho[pe] that days will pass before it is reached. *But* (?) with all this I am very uneasy that the *Queen Mother* is negotiating this agreement wit[h] her son, and I far from them, for I cannot learn in detail whether there is something mixed up in it against His Majesty's service. And if any[thing] consoles me, it is to see the state this King is in, and how little he is esteemed in his *kingdom*. |
| Yendo oy a missa me encontre con [e]l de *Venecia* (?), y llegando a tratar de lo que el de Alençon pedia, me [dixo]: «el concierto se hara, y luego acudira este Rey a lo de Gen[ova]». El hecha por la boca lo que tiene en el coraçon, que esta apassi[ona]dissimo, paresciendole que el Rey nuestro señor se ha de apoderar [de la] dicha Genova. Con todo esto, y lo demas que *aqui* bulle sobre este par[ticu]lar, entiendo que si se toma aquello de veras se podra po[n]er en e[xe]cucion primero que lo de *aqui* se componga. *Dios* lo haga como pu[ede], y yo se lo suplico. | Going to Mass today I met the one from *Venice* (?), and when we came to speak of what Alençon was asking, he [said] to me: "The agreement will be made, and then this King will attend to the affair of Gen[oa]". He lets out through his mouth what he has in his heart, for he is most impass[ion]ed, believing that the King our lord is to seize [the] said Genoa. With all this, and the rest that is stirring *here* about this mat[t]er, I understand that, if that business is taken up in earnest, it can be carried out before things *here* are settled. May *God* do it as He c[an], and so I beseech Him. |
| Guarde nuestro señor y prospere la serenissima pers[ona] y estado de V. Alteza con la vida que sus servidores desseamos. De [Paris], a 2 de octubre 1575. | May our Lord keep and prosper the most serene person and estate of Your Highness, with the life that we your servants desire. From [Paris], 2 October 1575. |

<!-- /texto -->

Con notas sobre los nombres: [lectura en español](lectura_carta_1575.md) · [en inglés](lectura_carta_1575.en.md).

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Una cifra **silábica regular con nulos y nomenclátor**, manual, de las que usaban las embajadas españolas. Casi todos los signos son una sílaba. *Nulos* son signos que no valen nada, puestos para despistar. El *nomenclátor* es la lista de palabras con signo propio.

**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** comparando la carta del 3 de octubre con su transcripción de la época.

![Arriba, doce signos de la carta del 3 de octubre con su valor debajo: que so bre es to par ti cu lar me n te. Abajo, la transcripción de la época: particularmente a passado](docs/img/sobre_este_particular.jpg)

*Carta del 3 de octubre, f. 599r, línea 12, y debajo la transcripción hecha en 1575 (f. 601r). En rojo, lo que vale cada signo. El copista de la época no copió «sobre esto». Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con los valores añadidos.*

**1. La regla: el signo da la consonante y la marca da la vocal.**

| Marca | Se escribe aquí | Añade | Ejemplo con la t |
|:---:|:---:|:---:|:---:|
| Acento encima | `'` | a | `e'` = ta |
| Cruz detrás | `+` | e | `e+` = te |
| Punto encima | `.` | i | `e.` = ti |
| Una b detrás | `b` | o | `eb` = to |
| Cola larga detrás | `s` | u | `es` = tu |
| Sin marca | | nada | la consonante sola |
| Raya que cruza el signo | `-` | r | `e-'` = tra |
| Raya por debajo | `_` | l | `n_'` = bla |
| Dos puntos encima | `:` | signo nulo | `8:` = nada |

**2. Consonante y vocal.** Solo se ponen los signos vistos en las dos cartas; «·» quiere decir que no ha salido.

| Valor | a | e | i | o | u | sola |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **b** | · | `n+` | `n.` | `nb` | `ns` | `n` |
| **c** | `9'` `9^` | `9+` | `9.` | `9b` | `9s` | `9` |
| **ch** | `C'` | `C+` | · | `Cb` | · | · |
| **d** | `8'` | `8+` `8+.` | `8.` | `8b` | `8s` | `8` |
| **f** | `7'` | `7+` | `7.` | `7b` | `7s` | · |
| **g** | `6'` `6^` | `6+` | `6.` | `6b` | `6s` | `6` |
| **h** | `s'` `s^` | `s+` | `s.` | `sb` | · | `s` |
| **j** | · | · | · | `Eb` | `Es` | · |
| **l** | `4'` | `4+` | `4.` | `4b` | `4s` | `4` `Y` |
| **ll** | `16'` | `16+` | · | `16b` | · | · |
| **m** | `3'` `3^` | `3+` | `3.` | `3b` | `3s` | `3` |
| **n** | `2'` | `2+` | `2.` | `2b` | `2s` | `2` |
| **ñ** | `18'` | · | `18.` | `18b` | · | · |
| **p** | `a'` | `a+` | `a.` | `ab` | `as` | `a` |
| **qu** | `b's` | `b+` | `b.` | · | · | `b` |
| **r** | `c'` | `c+` | `c.` | `cb` | · | `c` |
| **rr** | · | `19+` | · | · | · | · |
| **s** | `d'` `d^` | `d+` | `d.` | `db` | `ds` | `d` `v` |
| **ss** | `20'` | · | · | · | · | · |
| **t** | `e'` `e^` | `e+` | `e.` | `eb` | `es` | `e` |
| **v** | `f'` | `f+` | `f.` `14.` | `fb` | `fs` | · |
| **x** | `g'` | · | · | `gb` | · | `g` |
| **y** | `h'` | `h+` | · | `hb` | `hs` | `x` |
| **z** | · | `H+` | `i` | `Hb` | · | `G` |

**3. Grupos con r y con l.**

| Valor | a | e | i | o | u | solo |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **bl** | `n_'` | `n+_` | · | `n_b` | · | · |
| **br** | · | `n+-` | · | · | · | · |
| **cl** | `9_'` | · | · | · | · | · |
| **cr** | · | `9+-` | `9_.` `9-.` | · | · | · |
| **dr** | `8-'` | `8+-` | `8-.` | · | · | · |
| **fl** | · | · | · | `7_b` | · | · |
| **fr** | `7-'` | · | · | · | · | `7-` |
| **pl** | `a_'` | · | `a_.` | · | · | · |
| **pr** | `a-'` | `a+-` `#+-` | `a-.` | `ab-` | · | · |
| **tr** | `e-'` | `e+-` | `e-.` | `eb-` | · | · |
| **vr** | · | `f+-` | · | · | · | · |

**4. Sílabas acabadas en consonante.** El punto marca el sitio de la vocal: «p·r» es par, per, por. El asterisco marca los valores deducidos por el sentido.

| Valor | a | e | i | o | u | sola |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **·l** | `Y'` | `Y+` | `Y.` | · | · | · |
| **·n** | `o-'` | `o+` | `o-.` | `ob` | `os` | · |
| **·r** | `T'`\* | `tt+` | · | `Tb`\* | · | · |
| **·s** | `v'` | `v+` | `o.` `v.` | · | · | · |
| **c·r** | `D'` | · | · | `Db` | · | · |
| **d·r** | `w'` | `w+` | `w.` | `wb` | · | · |
| **d·s** | `U'` | · | · | `Ub` | · | · |
| **l·r** | `p_-'` | · | · | · | · | · |
| **l·s** | `p_'` | `p_+` | · | `p_b` | · | · |
| **m·r** | · | `M+-`\* (?) | · | · | · | · |
| **m·s** | `M'` | · | · | `Mb`\* | · | · |
| **n·s** | `t2-'` | `t2+` | · | `t2b` | · | · |
| **p·r** | `#'` | `#+` | · | `#b` | · | · |
| **r·s** | `q_'` `q'` | `q+` `q_+` | · | `q_b` | · | · |
| **s·s** | `v-'`\* | `v-+`\* | · | `v-b`\* | `v-s`\* | · |

**5. Letras y palabras con signo propio.** `o-` = a · `r` = e · `13` = o · `14` = u · `x` = y · `i` = zi · `b'` = qua · `6.s` = gui\* · `G` = z · `mi` = rey · `mo` = *reyna* · `mu` = *reyno* · `go` = qual · `te` = señoria · `ta` = señor · `Zo` = su magestad · `ar` = vuestra Alteza · `af` = Turco · `EB` = tambien · `uf` = *Venecia* (?).

**6. Palabras escritas con un número.** Dentro de cada serie van por orden alfabético. En cursiva, las deducidas por el sentido y por ese orden; las demás las da la transcripción de la época.

| Serie | Número y palabra |
|:---:|:---|
| Número sin raya | 25 *agora* (?) · 27 *Alemania* · 40 *aqui* · 45 armada · 49 assi · 53 aunque |
| Raya encima | 12 como · 48 *daño* · 57 *despues* (?) · 58 dicho · 64 *Dios* · 72 duque |
| Raya y un 2 | 41 *Francia* · 54 Genova · 57 *hay* (?) · 67 *hazia* |
| Raya y una o | 20 *madre* · 45 muy · 81 para · 82 para que · 83 parte · 89 *pero* (?) |
| Raya y un acento | 58 dicha |

**Cuánta seguridad hay.** De los 825 signos de la carta del 2 de octubre, 786 (95 %) tienen un valor que sale de la regla o de la transcripción de la época; 30 (4 %) se deducen del sentido y del orden, y 9 (1 %) son dudosos o no se leen. Eso mide la clave, no los errores al mirar cada signo.

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

---

### Un signo corregido y un apoyo de la época · 25 de diciembre de 2026

![Trozo de la carta con el valor de cada signo debajo: Saverna sin que el duque de](docs/img/sin_que_el_duque.jpg)

*Folio 597r, final de la línea 3: «…Saverna sin que el duque de…». En rojo, lo que vale cada signo; el nombre del duque queda bajo el margen. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con los valores añadidos.*

- **Se corrige un signo de la transcripción:** el que vale «si» en «sin que» lleva un punto, no dos. La lectura ya lo traía bien; la clave y la prueba no cambian.
- **La carta del día 3 confirma parte de lo leído:** cuenta la salida de Memoransi y de los demás presos (f. 601v). Es un apoyo de contenido, no una prueba de cada signo.

---

### Prueba 1, repaso y primera lectura · 25 de diciembre de 2026

![Línea de la carta con el valor de cada signo debajo: con mucho cuydado que la reyna madre](docs/img/reyna_madre.jpg)

*Folio 597v, línea 1: «…con mucho cuydado que la Reyna madre…». En rojo, lo que vale cada signo; «reyna» y «madre» se han deducido. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con los valores añadidos.*

**En una frase:** una carta que ya se leía en 1575 ha dado la clave de la del día anterior.

- **La clave sale de la carta del 3 de octubre,** comparando sus signos con la transcripción que alguien hizo entonces (f. 601).
- **Funciona donde no se había usado:** 84 % de parecido, frente al 28 % de la mejor clave barajada (prueba 1).
- **El repaso separó signos que se confundían.** Tres parecidos a una «o» valen *an*, *das* y *mas*. Con esos cambios el parecido sube al 86 %, pero ya no es una prueba independiente.

**Predicciones que fallaron.** Ninguna; solo ha habido una prueba.

**Lo que no se puede afirmar.** Que la lectura sea exacta, ni que seamos los primeros en leerla.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Lee la clave cerrada la parte reservada de la carta del 3 de octubre? | **Sí**: parecido de 0,84; hacía falta 0,65, y la mejor clave barajada da 0,28 |

## Lo siguiente

1. Que una persona experta en paleografía o en la época revise la lectura.
2. Una segunda transcripción independiente, a ser posible humana.
3. Fotos con el tomo más abierto, para ver los finales de línea.
4. Otras cartas de Zúñiga del mismo tomo: ayudarían con los números que salen una sola vez.

## Límites

- Una sola transcripción, repasada por quien ya conocía la clave.
- **La reserva no era del todo ciega:** quien hizo la clave ya había copiado el castellano de ese trozo, aunque no lo usó.
- La reserva es de la carta del 3. La del 2 no tiene texto antiguo con que compararla: su apoyo es que la misma clave da en ella castellano seguido.
- «89 = *pero*» tiene un problema: en la carta del 3 el copista de la época puso ahí «y».
- La predicción se guardó en el historial antes que el resultado, pero ese historial se hizo en el ordenador del autor y se publicó después.
- La firma y la fecha se ven en la hoja. Que «Vuestra Alteza» sea don Juan de Austria se deduce del tomo.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_carta_1575.md`](lectura_carta_1575.md) | **Lectura** seguida, con notas |
| [`lectura_carta_1575.en.md`](lectura_carta_1575.en.md) | La misma lectura, en inglés |
| [`informe_carta_1575.md`](informe_carta_1575.md) | Registro de trabajo: prueba y decisiones |
| [`resultados/transcripcion_v2_carta2.txt`](resultados/transcripcion_v2_carta2.txt) | Los signos de la carta del 2, línea a línea |
| [`resultados/f601_transcripcion_epoca.txt`](resultados/f601_transcripcion_epoca.txt) | Copia de la transcripción de la época de la carta del 3 |
| [`analisis/tabla_1575.py`](analisis/tabla_1575.py) | La clave cerrada con que se hizo la prueba 1 |
| [`analisis/tabla_1575_v2.py`](analisis/tabla_1575_v2.py) | Lo añadido en el repaso |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos: URL, fecha, licencia y SHA-256 |

## Cómo reproducirlo

Hace falta Python 3.11; para las figuras, también Pillow y PyMuPDF. Las fotos no se incluyen: se descargan del visor de la BNE siguiendo [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_reserva.py . comprobar
python3 -I analisis/leer.py . 2 v2
```

La primera orden compara huellas; la segunda repite la prueba 1 y vuelve a escribir su resultado; la tercera da la carta sílaba a sílaba. La transcripción la hizo un modelo mirando las imágenes, así que no se repite con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Documentos relativos a don Juan de Austria*, Mss/783, imágenes 515 a 520 ([ficha](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2)), CC BY 4.0.
- La transcripción del f. 601, de la que sale la clave, es de una mano de 1575.
- La pista de que la carta estaba sin descifrar viene de Cyphersolver ([entrada 11982](https://cyphersolver.com/solve/11982.html)).
- Edición consultada para buscar lecturas anteriores: A. Pacini, *Fonti spagnole sulla crisi genovese del 1575-1576*, volúmenes [1](https://zenodo.org/records/14530389) y [2](https://zenodo.org/records/14530764), CC BY 4.0.

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
