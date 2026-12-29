# The Paris letter of 1575: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1524-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1575-paris).

> **Status: the key has been found and the letter reads as continuous text.** It was drawn from another letter by the same author, which survives with a transcription of the time, and tested on a passage that had been set aside. Seven doubtful signs remain, along with what the margin hides. It still needs review by a human expert. [The reading is here](lectura_carta_1575.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-the-letter-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What comes next](#what-comes-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 25 December 2026, after test 1 and the recheck of the signs.*

On 2 October 1575 Diego de Zúñiga, Philip II's ambassador in France, wrote Don John of Austria a letter that is almost entirely in cipher. It is kept at the Biblioteca Nacional de España (Mss/783, f. 597r-v). We looked for earlier readings and found none, though the search was not exhaustive; archives have not been searched.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to those sixteenth-century texts.

![A page of the letter: one line in Spanish and, below it, inside a red box, four lines of letters, numbers and signs](docs/img/de_claro_a_cifra.jpg)

*Folio 597r. It begins in clear, "A los 26 del passado escrivi a V. Alteza" (On the 26th of last month I wrote to Your Highness), and goes on in cipher. The box marks four lines: the two thousand horse and the crossing at Saverne. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the mark added.*

### What we know

- **What it is about.** An army enters France from Germany; the Queen Mother negotiates with her son, the Duke of Alençon, and Zúñiga fears that the agreement may harm Philip II. At the end he turns to Genoa.
- **The system is very regular:** the sign gives the consonant and a mark gives the vowel. There are also nulls, and words written as a number.
- **The key works on text that was not used to make it.** On the passage set aside from the letter of 3 October, the reading is 84% similar to the period transcription. 65% was required, and the best of 200 shuffled keys reached 28% (test 1).
- **The letter of the 2nd uses the same system.** 93.5% of its signs also occur in the letter of the 3rd.
- **The next day's letter supports it.** According to the transcription of 1575, on 3 October Zúñiga reports that "last night" Marshal Memoransi (Montmorency) left the Bastille and that the others held on Alençon's account were released: just what Alençon asks for in the letter of the 2nd.
- **The numbered words run in Spanish alphabetical order:** 12 *como*, 58 *dicho*, 72 *duque*. The eleven confirmed by the period transcription all obey it.

### What we do not know

- **Seven signs** have a doubtful value, marked "(?)".
- **What the inner margin hides.** Almost every line loses a letter or more at its end; whatever stands in [ ] is ours.
- **How often the transcription is wrong.** The same reader, a Claude model, made it and rechecked it.

It is a sister project of the London letters of [1687](https://github.com/coforfe/carta-londres-1687) and [1624](https://github.com/coforfe/carta-londres-1624), the [Voynich manuscript tests](https://github.com/coforfe/voynich-decipherment-tests) and the [Libro Mudo of the Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte).

<!-- contexto -->
## Historical context and people

**Why it was written.** France was in its fifth war of religion. In September the Duke of Alençon, younger brother of King Henry III, had fled the court and put himself at the head of the malcontents. Meanwhile troops were coming in from Germany.

**What was worrying them.** That the Queen Mother might reconcile her sons through an agreement harmful to Philip II. With France at peace, its king could step in at Genoa, which was vital to Spain. “The name of agreement troubles me, and not a little,” writes Zúñiga. The truce came in November.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg"><img src="docs/img/retratos/1573_don_juan_de_austria.jpg" width="110" alt="Portrait of Don John of Austria"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/John_of_Austria">Don John of Austria</a></b><br>recipient</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Catarina_de%27_Medici_Uffizi.jpg"><img src="docs/img/retratos/1575_paris_catalina_de_medicis.jpg" width="110" alt="Portrait of Catherine de' Medici"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Catherine_de%27_Medici">Catherine de' Medici</a></b><br>the queen mother, years earlier</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Quesnel_Henry_III_of_France_in_Polish_hat.jpg"><img src="docs/img/retratos/1575_paris_enrique_iii.jpg" width="110" alt="Portrait of Henry III"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Henry_III_of_France">Henry III</a></b><br>King of France</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Fd%27Alen%C3%A7on.jpg"><img src="docs/img/retratos/1575_paris_duque_de_alencon.jpg" width="110" alt="Portrait of The Duke of Alençon"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Francis,_Duke_of_Anjou">The Duke of Alençon</a></b><br>the rebel brother</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Clouet-montmorencyfran%C3%A7ois.jpg"><img src="docs/img/retratos/1575_paris_mariscal_de_montmorency.jpg" width="110" alt="Portrait of Marshal Montmorency"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Fran%C3%A7ois_de_Montmorency,_2nd_Duke_of_Montmorency">Marshal Montmorency</a></b><br>in prison</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Birague-Ren%C3%A9.jpg"><img src="docs/img/retratos/1575_paris_birague.jpg" width="110" alt="Portrait of Birague"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Ren%C3%A9_de_Birague">Birague</a></b><br>counsellor</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Albert-de-Gondi.jpg"><img src="docs/img/retratos/1575_paris_retz.jpg" width="110" alt="Portrait of Retz"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Albert_de_Gondi">Retz</a></b><br>counsellor</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Philippe_Hurault_de_Cheverny_-_ch%C3%A2teau_de_Beauregard.jpg"><img src="docs/img/retratos/1575_paris_cheverny.jpg" width="110" alt="Portrait of Cheverny"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philippe_Hurault_de_Cheverny">Cheverny</a></b><br>counsellor</sub></td>
</tr>
</table>

- *Writer:* **Diego de Zúñiga**, Philip II's ambassador in France. He is not the Zúñiga of the Rome letter.
- *Recipient:* **[Don John of Austria](https://en.wikipedia.org/wiki/John_of_Austria)**.
- *Mentioned:* **[Catherine de' Medici](https://en.wikipedia.org/wiki/Catherine_de%27_Medici)**, the Queen Mother; the **[Duke of Alençon](https://en.wikipedia.org/wiki/Francis,_Duke_of_Anjou)**; **[Henry III](https://en.wikipedia.org/wiki/Henry_III_of_France)**; **[Marshal Montmorency](https://en.wikipedia.org/wiki/Fran%C3%A7ois_de_Montmorency,_2nd_Duke_of_Montmorency)**, imprisoned on Alençon's account; and the counsellors Alençon wants removed: **[Birague](https://en.wikipedia.org/wiki/Ren%C3%A9_de_Birague)**, **[Retz](https://en.wikipedia.org/wiki/Albert_de_Gondi)** and **[Cheverny](https://en.wikipedia.org/wiki/Philippe_Hurault_de_Cheverny)**.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Don John of Austria:** Alonso Sánchez Coello, 1567. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg)
- **Catherine de' Medici:** attributed to Germain Le Mannier, 1547-1559. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Catarina_de%27_Medici_Uffizi.jpg)
- **Henry III:** attributed to Étienne Dumonstier, about 1580-1586. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Quesnel_Henry_III_of_France_in_Polish_hat.jpg)
- **The Duke of Alençon:** anonymous, 1572. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fd%27Alen%C3%A7on.jpg)
- **Marshal Montmorency:** school of François Clouet, about 1557. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Clouet-montmorencyfran%C3%A7ois.jpg)
- **Birague:** anonymous, 18th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Birague-Ren%C3%A9.jpg)
- **Retz:** Jean de Court, second half of the 16th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Albert-de-Gondi.jpg)
- **Cheverny:** French, anonymous, 17th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Philippe_Hurault_de_Cheverny_-_ch%C3%A2teau_de_Beauregard.jpg)

</details>

<!-- /contexto -->

## What the letter says, in Spanish and English

The Spanish keeps the spelling of the cipher; punctuation and capitals are ours. "[ ]" is supplied from the sense; "(?)", doubtful. In italics, words written as a single number or sign whose value was deduced. The opening ("A los 26…") and the farewell ("Guarde…") are in clear in the original. Reading by a Claude model, without expert review.

<!-- texto -->
| Spanish | English |
|:---|:---|
| A los 26 del passado escrivi a V. Alteza. Lo que *hay* (?) es que los dos mil cavallos que se juntavan en la raya de *Alemania* para en[trar] *aqui* en *Francia* han passado por las montañas de Saverna sin que el duque de […] se lo haya podido estorvar, y *agora* (?) dizen que los anda siguien[do] por ver si les podria hazer algun *daño*. | On the 26th of last month I wrote to Your Highness. What *there is* (?) is that the two thousand horse that were gathering on the border of *Germany* to en[ter] *here* into *France* have crossed the mountains of Saverne without the Duke of […] having been able to prevent it, and *now* (?) they say that he keeps following them to see whether he could do them some *harm*. |
| La *Reyna madre* fue en seguimiento de su hijo el de Alençon *hazia* Bles, y [havien]do el passado la Loyre a vado, por haver sido *aqui* el verano muy se[co], concertaron de verse en una casa [d]este Rey que se llama Cham[bor], dos leguas de la dicha Bles, donde le hablo la dicha *Reyna madre*. | The *Queen Mother* went after her son, the Duke of Alençon, *towards* Blois; and he having crossed the Loire by a ford, because the summer *here* has been very dry, they agreed to meet in a house of this King's called Cham[bord], two leagues from the said Blois, where the said *Queen Mother* spoke with him. |
| Y lo que ha re[sul]tado de la platica es que el de Alençon pide que en primer [lu]gar suelten a todos los que estan presos por su respecto, [al] marichal Memoransi y otros, y assi se dize que los soltaran; que se haga suspension de armas por tres meses para tratar d[el con]cierto; que quiten de cabe este Rey al chanciller Virago, al mari[chal] de Res, Mos. de Chaverñi y Mos. de Gap, que los tiene por sospechosos [en] sus cosas; que le den la villa de Bles o Orleans, donde pue[da] estar seguro entre tanto que se tratare del dicho concierto. El dara por su parte dos cavalleros en rehenes, *assi* (?) que este Rey es co[ntento] (?), y que lo que el propondra *despues* (?) para el dicho concierto seran cosas justas y razonables, que sabe que no se las podran negar. | And what has re[sul]ted from the talk is that Alençon asks that, first of all, all those who are prisoners on his account be released, Marshal Montmorency and others, and so it is said that they will release them; that there be a suspension of arms for three months, to negotiate the [ag]reement; that they remove from this King's side the Chancellor Birague, Marshal Retz, Monsieur de Cheverny and Monsieur de Gap, whom he holds suspect in his affairs; that they give him the town of Blois or Orléans, where he may be safe while the said agreement is being negotiated. He for his part will give two gentlemen as hostages, *so* (?) that this King is con[tent] (?), and that what he will propose *afterwards* (?) for the said agreement will be just and reasonable things, which he knows cannot be refused him. |
| Y h[asta] (?) el nombre de concierto me da pena, y no pequeña; todavia, vi[endo que] lo que el de Alençon pide [es] solamente por prevencion, me da espe[rança] que passaran dias antes que se venga a el. *Pero* (?) con todo esto me [tiene] con mucho cuydado que la *Reyna madre* este tratando este concierto co[n] su hijo, y yo lejos dellos, por no poder entender particularmente si ay algo mezclado en el contra el servicio de su magestad. Y si al[go] me consuela es ver de la manera que esta este Rey, y en lo poco [que] es tenido en su *reyno*. | And e[ven] (?) the name of agreement troubles me, and not a little; yet, see[ing that] what Alençon asks [is] only by way of precaution, it gives me ho[pe] that days will pass before it is reached. *But* (?) with all this I am very uneasy that the *Queen Mother* is negotiating this agreement wit[h] her son, and I far from them, for I cannot learn in detail whether there is something mixed up in it against His Majesty's service. And if any[thing] consoles me, it is to see the state this King is in, and how little he is esteemed in his *kingdom*. |
| Yendo oy a missa me encontre con [e]l de *Venecia* (?), y llegando a tratar de lo que el de Alençon pedia, me [dixo]: «el concierto se hara, y luego acudira este Rey a lo de Gen[ova]». El hecha por la boca lo que tiene en el coraçon, que esta apassi[ona]dissimo, paresciendole que el Rey nuestro señor se ha de apoderar [de la] dicha Genova. Con todo esto, y lo demas que *aqui* bulle sobre este par[ticu]lar, entiendo que si se toma aquello de veras se podra po[n]er en e[xe]cucion primero que lo de *aqui* se componga. *Dios* lo haga como pu[ede], y yo se lo suplico. | Going to Mass today I met the one from *Venice* (?), and when we came to speak of what Alençon was asking, he [said] to me: "The agreement will be made, and then this King will attend to the affair of Gen[oa]". He lets out through his mouth what he has in his heart, for he is most impass[ion]ed, believing that the King our lord is to seize [the] said Genoa. With all this, and the rest that is stirring *here* about this mat[t]er, I understand that, if that business is taken up in earnest, it can be carried out before things *here* are settled. May *God* do it as He c[an], and so I beseech Him. |
| Guarde nuestro señor y prospere la serenissima pers[ona] y estado de V. Alteza con la vida que sus servidores desseamos. De [Paris], a 2 de octubre 1575. | May our Lord keep and prosper the most serene person and estate of Your Highness, with the life that we your servants desire. From [Paris], 2 October 1575. |

<!-- /texto -->

With notes on the names: [reading in English](lectura_carta_1575.en.md) · [in Spanish](lectura_carta_1575.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **regular syllabic cipher with nulls and a nomenclator**, done by hand, of the kind Spanish embassies used. Almost every sign is a syllable. *Nulls* are signs that stand for nothing, put there to mislead. The *nomenclator* is the list of words with a sign of their own.

**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** by comparing the letter of 3 October with its period transcription.

![Above, twelve signs from the letter of 3 October with their values below: que so bre es to par ti cu lar me n te. Below, the period transcription: particularmente a passado](docs/img/sobre_este_particular.jpg)

*Letter of 3 October, f. 599r, line 12, and below it the transcription made in 1575 (f. 601r). In red, the value of each sign. The period copyist left out “sobre esto” (about this). Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the values added.*

**1. The rule: the sign gives the consonant and the mark gives the vowel.**

| Mark | Written here as | Adds | Example with t |
|:---:|:---:|:---:|:---:|
| Accent above | `'` | a | `e'` = ta |
| Cross after | `+` | e | `e+` = te |
| Dot above | `.` | i | `e.` = ti |
| A b after | `b` | o | `eb` = to |
| Long tail after | `s` | u | `es` = tu |
| No mark | | nothing | the consonant alone |
| Stroke across the sign | `-` | r | `e-'` = tra |
| Stroke below | `_` | l | `n_'` = bla |
| Two dots above | `:` | null sign | `8:` = nothing |

**2. Consonant and vowel.** Only signs seen in the two letters are shown; “·” means it has not turned up.

| Value | a | e | i | o | u | alone |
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

**3. Groups with r and l.**

| Value | a | e | i | o | u | alone |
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

**4. Syllables ending in a consonant.** The dot marks the place of the vowel: “p·r” is par, per, por. The asterisk marks values deduced from the sense.

| Value | a | e | i | o | u | alone |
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

**5. Letters and words with a sign of their own.** `o-` = a · `r` = e · `13` = o · `14` = u · `x` = y · `i` = zi · `b'` = qua · `6.s` = gui\* · `G` = z · `mi` = rey (king) · `mo` = *reyna* (queen) · `mu` = *reyno* (kingdom) · `go` = qual (which) · `te` = señoria (Signoria) · `ta` = señor (lord) · `Zo` = su magestad (His Majesty) · `ar` = vuestra Alteza (Your Highness) · `af` = Turco (the Turk) · `EB` = tambien (also) · `uf` = *Venecia* (Venice) (?).

**6. Words written as a number.** Within each series they run in Spanish alphabetical order. In italics, those deduced from the sense and from that order; the others are given by the period transcription.

| Series | Number and word |
|:---:|:---|
| Bare number | 25 *agora* (now) (?) · 27 *Alemania* (Germany) · 40 *aqui* (here) · 45 armada (fleet) · 49 assi (thus) · 53 aunque (although) |
| Bar above | 12 como (like, as) · 48 *daño* (harm) · 57 *despues* (afterwards) (?) · 58 dicho (the said) · 64 *Dios* (God) · 72 duque (duke) |
| Bar and a 2 | 41 *Francia* (France) · 54 Genova (Genoa) · 57 *hay* (there is) (?) · 67 *hazia* (towards) |
| Bar and an o | 20 *madre* (mother) · 45 muy (very) · 81 para (for, to) · 82 para que (so that) · 83 parte (part) · 89 *pero* (but) (?) |
| Bar and an accent | 58 dicha (the said (f.)) |

**How certain it is.** Of the 825 signs in the letter of 2 October, 786 (95%) have a value that follows from the rule or from the period transcription; 30 (4%) are deduced from sense and order, and 9 (1%) are doubtful or unread. That measures the key, not the mistakes made when looking at each sign.

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections are kept below, as they were written.*

---

### One sign corrected, and support from the period · 25 December 2026

![Part of the letter with the value of each sign below: Saverna sin que el duque de](docs/img/sin_que_el_duque.jpg)

*Folio 597r, end of line 3: "…Saverna sin que el duque de…" (Saverne without the Duke of). In red, the value of each sign; the duke's name is hidden by the margin. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the values added.*

- **One sign of the transcription is corrected:** the one that stands for "si" in "sin que" has one dot, not two. The reading already had it right; the key and the test do not change.
- **The letter of the 3rd confirms part of what was read:** it reports the release of Montmorency and the other prisoners (f. 601v). That supports the content; it does not test each sign.

---

### Test 1, recheck and first reading · 25 December 2026

![A line of the letter with the value of each sign below: con mucho cuydado que la reyna madre](docs/img/reyna_madre.jpg)

*Folio 597v, line 1: "…con mucho cuydado que la Reyna madre…" (very uneasy that the Queen Mother). In red, the value of each sign; "reyna" and "madre" were deduced. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the values added.*

**In one sentence:** a letter that could already be read in 1575 has given the key to the one written the day before.

- **The key comes from the letter of 3 October,** by comparing its signs with the transcription someone made at the time (f. 601).
- **It works where it had not been used:** 84% similarity, against 28% for the best shuffled key (test 1).
- **The recheck separated signs that had been confused.** Three that look like an "o" stand for *an*, *das* and *mas*. With those changes the similarity rises to 86%, but that is no longer an independent test.

**Predictions that failed.** None; there has only been one test.

**What cannot be claimed.** That the reading is exact, or that we are the first to read it.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does the closed key read the passage set aside from the letter of 3 October? | **Yes**: similarity of 0.84; 0.65 was required, and the best shuffled key gives 0.28 |

## What comes next

1. Review of the reading by an expert in palaeography or in the period.
2. A second, independent transcription, preferably human.
3. Photographs with the volume opened wider, to see the line ends.
4. Other letters by Zúñiga in the same volume: they would help with the numbers that occur only once.

## Limits

- A single transcription, rechecked by a reader who already knew the key.
- **The passage set aside was not fully blind:** whoever made the key had already copied its Spanish text, though without using it.
- That passage belongs to the letter of the 3rd. The letter of the 2nd has no old text to compare it with: its support is that the same key gives continuous Spanish in it.
- "89 = *pero*" (but) has a problem: in the letter of the 3rd the period copyist wrote "y" (and) there.
- The prediction was saved in the history before the result, but that history was made on the author's computer and published afterwards.
- The signature and the date can be seen on the sheet. That "Your Highness" is Don John of Austria is inferred from the volume.

## Where to read the results

Most of the working files are in Spanish.

| File | Contents |
|:---|:---|
| [`lectura_carta_1575.en.md`](lectura_carta_1575.en.md) | **Reading** as continuous text, in English |
| [`lectura_carta_1575.md`](lectura_carta_1575.md) | The same reading in Spanish, with notes |
| [`informe_carta_1575.md`](informe_carta_1575.md) | Working record: test and decisions |
| [`resultados/transcripcion_v2_carta2.txt`](resultados/transcripcion_v2_carta2.txt) | The signs of the letter of the 2nd, line by line |
| [`resultados/f601_transcripcion_epoca.txt`](resultados/f601_transcripcion_epoca.txt) | Copy of the period transcription of the letter of the 3rd |
| [`analisis/tabla_1575.py`](analisis/tabla_1575.py) | The closed key used in test 1 |
| [`analisis/tabla_1575_v2.py`](analisis/tabla_1575_v2.py) | What the recheck added |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photographs: URL, date, licence and SHA-256 |

## How to reproduce it

You need Python 3.11, plus Pillow and PyMuPDF for the figures. The photographs are not included: download them from the BNE viewer following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_reserva.py . comprobar
python3 -I analisis/leer.py . 2 v2
```

The first command compares hashes; the second repeats test 1 and rewrites its result; the third gives the letter syllable by syllable. The transcription was made by a model looking at the images, so no script can repeat it.

## Credits

- Photographs: Biblioteca Nacional de España, *Documentos relativos a don Juan de Austria*, Mss/783, images 515 to 520 ([record](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2)), CC BY 4.0.
- The transcription on f. 601, from which the key comes, is in a hand of 1575.
- The lead that the letter was undeciphered comes from Cyphersolver ([entry 11982](https://cyphersolver.com/solve/11982.html)).
- Edition consulted in the search for earlier readings: A. Pacini, *Fonti spagnole sulla crisi genovese del 1575-1576*, volumes [1](https://zenodo.org/records/14530389) and [2](https://zenodo.org/records/14530764), CC BY 4.0.

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
