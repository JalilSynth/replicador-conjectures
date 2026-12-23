# Criterio para la conjetura 193 — UGA leído como glicina en algunos *Bacteroidota*

**Escrito antes de mirar ningún resultado.** Solo verifiqué de antemano qué
ensamblados traen anotación (5 de los 9 traen GFF con anticodones; los otros 4 se
analizan con predicción de genes propia). Este archivo va en un commit anterior
al del código y al del veredicto.

## Qué afirma el catálogo

Que varios *Bacteroidota* de código estándar guardan un locus con un gen de ARNt
de anticodón UCA (complementario a UGA), casi siempre predicho como ARNt de
glicina, pegado a un gen parecido a RNasa III, con un segundo ARNt de anticodón
UCG o CCG, y a pocos kilobases de un gen lleno de codones UGA en marco. Que ese
locus no viene de contaminación con *Absconditabacteria* porque **el 28% de los
genes ordinarios a ~10 kb terminan en UGA**, cosa que no pasaría si el ADN fuera
de un organismo que no usa UGA como paro. Y que esos genes ricos en UGA tienen un
**GC de tercera posición de 0.24–0.46 contra 0.60–0.69** de sus vecinos.

## Qué queda fuera de alcance

Todo lo que necesita GTDB y DIAMOND: la glicina de consenso en los alineamientos
(82 de 175 posiciones), el homólogo más cercano, el CGA leído como triptófano, el
dN/dS y los conteos de 2,001 ARNt sobre contigs públicos, que piden tRNAscan-SE
sobre todo el INSDC. Nada de eso se confirma ni se refuta aquí, y así se dirá.

## Qué voy a medir, sobre los 9 ensamblados semilla

Sus definiciones, tal como las publican: locus = ARNt de anticodón UCA a ≤1.5 kb
del gen tipo RNasa III; gen rico en UGA = marco de ≥150 codones que solapa ≤20%
con marcos abiertos ordinarios, con ≥5 UGAs y ≥1.5 UGAs por 100 codones; vecindad
= 6 kb para el gen rico en UGA y ~10 kb para los genes ordinarios.

## Umbrales, fijados ahora

1. **El ARNt existe y es de glicina.** Se reproduce si **≥5 de los 9** ensamblados
   tienen un gen de ARNt con anticodón UCA (TCA en ADN) y si en **≥70%** de esos
   loci el isotipo predicho es glicina (ellos: 1,723/2,001 = 86%).
2. **El gen tipo RNasa III al lado.** Se reproduce si en **≥70%** de los loci hay
   un gen anotado como ribonucleasa III a ≤1.5 kb.
3. **El segundo ARNt.** Se reproduce si en **≥70%** de los loci hay otro ARNt con
   anticodón UCG o CCG a ≤6 kb.
4. **El gen rico en UGA cerca.** Se reproduce si en **≥70%** de los loci hay un
   marco rico en UGA a ≤6 kb (ellos: 18 de 20 especies).
5. **La prueba de contaminación.** Se reproduce si la fracción de genes ordinarios
   a ≤10 kb del locus que terminan en UGA cae **entre 0.20 y 0.40** (ellos 0.28).
   **Control propio que ellos no reportan:** la misma fracción en todo el genoma.
   Si las dos son iguales, el 28% no distingue nada y así se dirá, porque el
   argumento depende de que la vecindad del locus se parezca al hospedero.
6. **GC de tercera posición.** Se reproduce si, en los ensamblados con GC genómico
   >0.45, la mediana del GC3 de los marcos ricos en UGA queda **≥0.15 por debajo**
   de la de los genes vecinos.
7. **Mínimo para opinar.** Si aparecen menos de **3** loci con ARNt UCA, el
   veredicto es *no concluyente* y no se reporta ningún porcentaje como
   reproducción ni como refutación.

## Lo que haría falta de ellos

El criterio exacto de «gen parecido a RNasa III» (si es un perfil de Pfam o una
anotación), y qué cuenta como «gen ordinario» para la fracción del 28%: si son
los marcos del predictor bajo el código estándar o los genes anotados.
