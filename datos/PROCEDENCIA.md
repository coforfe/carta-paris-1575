# Procedencia de los datos

Todas las descargas son del 2026-12-25, con permiso de la persona usuaria para estos archivos y ninguno más. Los originales de `raw/` no se tocan.

## Biblioteca Nacional de España, Mss/783, imágenes 515 a 520

- **Obra:** «Documentos relativos a don Juan de Austria», s. XVI, 740 h., identificador corto 0173336265. El visor tiene 639 imágenes.
- **Ficha:** https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2
- **Derechos** (leídos en la ficha y el visor): «Obra en dominio público. CC BY 4.0 o equivalente. Atribución a la Biblioteca Nacional de España».
- **Cómo:** botón «Descargar» del visor, «PDF de esta página», de una en una. El servidor llama igual a todos; aquí solo se ha cambiado el nombre
  (`analisis/recoger.py`, que comprueba que no haya repetidos).

| Archivo | Imagen | Folios (izq. / dcha.) | Bytes | Dimensiones (px) | Hora | SHA-256 |
|:---|:---:|:---:|:---:|:---:|:---:|:---|
| `raw/bne_mss783_img515.pdf` | 515 | 596v / 597r (carta del 2) | 2.821.466 | 3213 × 2467 | 17:56 | `afb252ccad8fb4368091959897ef20304193b0138c43deeb11a3fc6c82c5496e` |
| `raw/bne_mss783_img516.pdf` | 516 | 597v / 598r (carta del 2) | 2.796.680 | 3213 × 2471 | 17:57 | `c0cf5928858ed1afef208dfe81e7eab0d1ea09508dba95e887ace9a4578bfa58` |
| `raw/bne_mss783_img517.pdf` | 517 | 598v / 599r (carta del 3) | 2.958.144 | 3340 × 2576 | 17:57 | `32e20fa490765efa80f3cb047e523803fd3e14649f3c055fa670b9d411185e2b` |
| `raw/bne_mss783_img518.pdf` | 518 | 599v / 600r (carta del 3) | 3.075.768 | 3310 × 2501 | 17:58 | `0c07c81c31eff44dbf08497b749ad569b21c449b1408fed22909b0382b8b7228` |
| `raw/bne_mss783_img519.pdf` | 519 | 600v / 601r (transcripción) | 3.172.659 | 3273 × 2524 | 17:58 | `cb34ac41b121876e37e26d11dca23a7aecdef7422cf22b2ba3f687b8f12f75d2` |
| `raw/bne_mss783_img520.pdf` | 520 | 601v / 602r (transcripción) | 2.980.485 | 3250 × 2504 | 17:58 | `99ec8d3d66a867b1fec181d7a33ea9ba1cc4d36214ef7a95252a610a636d85dc` |

**Comprobado:** cada PDF tiene una página y una imagen JPEG, extraída sin cambios en `derivados/imgN.jpeg`. **Inferido:** los folios de la izquierda, por la foliación
de los rectos.

## A. Pacini, «Fonti spagnole sulla crisi genovese del 1575-1576», volumen 1

- **Archivo:** `raw/pacini2020/Fonti_30_XXX-1.pdf`, 2.560.283 bytes, https://zenodo.org/records/14530389, CC BY 4.0.
- **SHA-256:** `f65b581b767a106faa663fd90025dd218958e14435fa5bffeee90d1d0d83f23e`. El MD5 coincide con el de Zenodo.
- **Qué cubre:** enero a 10 de agosto de 1575 (documentos 1 a 146). **No llega a octubre.** Sus abreviaturas de archivo son solo AGS (Simancas) y ASG (Génova).
- `derivados/pacini.txt` es el texto extraído del PDF.

## A. Pacini, la misma obra, volumen 2

- **Archivo:** `raw/pacini2020/Fonti_30_XXX-2.pdf`, 2.424.926 bytes, https://zenodo.org/records/14530764, CC BY 4.0. Descargado con permiso el 2026-12-25, 18:00.
- **SHA-256:** `af5641bc2e94775466230bd33859be38b215e2c1773bea39e12aa3c9ff0d6446`. El MD5 coincide con el de Zenodo.
- **Qué cubre:** desde el 20 de agosto de 1575 (documento 147) hasta mayo de 1576. `derivados/pacini2.txt` es el texto extraído del PDF.
