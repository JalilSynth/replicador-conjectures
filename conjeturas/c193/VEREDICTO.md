# Veredicto — conjetura 193: UGA leído como glicina en algunos *Bacteroidota*

**Resultado: parcial.** El ARNt existe y es de glicina, y la composición de bases
se reproduce. Pero el gen que define el locus no se puede identificar con lo
publicado, la asociación con los genes ricos en UGA sale en 5 de 9 en vez de 18
de 20, y la prueba contra contaminación pone un listón muy por debajo del fondo
del propio hospedero.

Criterio escrito antes de analizar: `CRITERIO.md`, commit `bf6caa7`.

Esta es la primera conjetura del lote en la que pude usar **la misma herramienta
que ellos**: tRNAscan-SE 2.0.12 con los modelos bacterianos e Infernal 1.1.5,
instalados desde bioconda. Antes de eso busqué el ARNt en la anotación pública y
no aparecía, por una razón que vale la pena contar (abajo).

## Resultados, criterio por criterio

| Criterio fijado de antemano | Umbral | Medido | Veredicto |
|---|---|---|---|
| 1. ARNt de anticodón UCA | ≥5 de 9 | **9 de 9**, uno por genoma, 56.7–80.5 bits | se reproduce |
| 1. Isotipo predicho glicina | ≥70% | **7 de 9** por el modelo isotípico (en los otros 2, glicina queda segunda por 0.3 y 3.7 bits) | se reproduce |
| 2. Gen tipo RNasa III a ≤1.5 kb | ≥70% | **0 de 9** con el dominio PF00636 | no verificable |
| 3. Segundo ARNt UCG o CCG a ≤6 kb | ≥70% | **5 de 9 = 56%** | no se cumple |
| 4. Gen rico en UGA a ≤6 kb | ≥70% | **5 de 9 = 56%** (ellos 18 de 20) | no se cumple |
| 5. Genes ordinarios a 10 kb que terminan en UGA | 0.20–0.40 | **mediana 0.250** (rango 0.111–0.500) | se cumple |
| 6. GC de tercera posición más bajo en los ricos en UGA | caída ≥0.15 | **4 de 4** loci elegibles (0.194, 0.301, 0.425, 0.486) | se reproduce |

## El ARNt supresor existe, y la anotación pública lo esconde

Los nueve ensamblados semilla llevan **exactamente un** gen de ARNt con anticodón
UCA, que tRNAscan-SE clasifica como supresor (`Sup`) con puntajes de 56.7 a 80.5
bits. El modelo isotípico pone a **glicina como el mejor isotipo en 7 de los 9**,
y entre los dos primeros en los nueve; el competidor habitual es histidina, por
muy poco. El catálogo reporta 1,723 de 2,001 (86%) predichos como glicina, así
que mi 7 de 9 (78%) cae donde debe.

Pero hay un detalle que conviene decir porque afecta a cualquiera que quiera
repetir esto: **cinco de los nueve ensamblados traen anotación pública de NCBI o
ENA, y ninguno de los cinco anota este ARNt.** Están anotados con tRNAscan-SE
2.0.7, o sea con la misma herramienta, y aun así el ARNt supresor no aparece en
el GFF. Es decir que el locus es invisible para quien trabaje con la anotación
publicada; hay que volver a correr el escaneo sobre el ADN. Mis primeros conteos
dieron cero por eso, y fue solo al instalar tRNAscan-SE cuando aparecieron los
nueve.

## El gen que define el locus no se puede identificar

Su locus se define como el ARNt a ≤1.5 kb de «un gen parecido a RNasa III». Con
el dominio de RNasa III de Pfam (PF00636, umbral de confianza de la propia Pfam)
no hay **ninguno** cerca de ninguno de los nueve loci. El perfil funciona: en el
genoma cerrado encuentra la RNasa III de verdad con 71.0 bits, a 77 kb del locus.

En ese genoma cerrado los vecinos inmediatos del ARNt son, a 180 pb de un lado,
una proteína de familia Fic, y a 226 pb del otro, una proteína hipotética. Será
esa la «parecida a RNasa III», pero no hay cómo saberlo desde fuera: no publican
ni el perfil, ni el umbral, ni un identificador de proteína. Es el mismo problema
que en la [176](../c176), donde tampoco se podía reconstruir el detector.

## Los genes ricos en UGA no están donde deberían

Aplicando su definición al pie de la letra (marco de ≥150 codones, solape ≤20%
con marcos ordinarios, ≥5 UGAs y ≥1.5 por 100 codones), solo **5 de los 9** loci
tienen un gen rico en UGA a 6 kb. Y en **3 de los 4 que faltan no hay un solo
marco rico en UGA en todo el cóntigo**, no es que esté un poco más lejos. En el
genoma cerrado el más cercano está a 40 kb.

Dos de los loci están a menos de 1 kb del borde de su cóntigo, que es justo la
explicación que ellos mismos anotan como limitación. Pero eso explica, como mucho,
los casos truncados; en un cromosoma cerrado el gen rico en UGA sencillamente no
está al lado.

## La prueba contra contaminación mide el hospedero, no el locus

Su argumento es que el locus no viene de ADN contaminante de
*Absconditabacteria*, porque el 28% de los genes ordinarios a ~10 kb terminan en
UGA, y *Absconditabacteria* no usan UGA como paro. La cifra se reproduce: mi
mediana a 10 kb es **0.250**.

El control que agregué, y que ellos no reportan, es la misma fracción en **todo
el genoma**: sale de **0.165 a 0.319**, mediana 0.274. O sea que la vecindad del
locus es indistinguible del resto del genoma del hospedero. Eso apoya su
conclusión —el ADN parece del hospedero, no de otro organismo—, pero deja claro
que el 28% no dice nada *sobre el locus*: es el uso de codón de paro de esos
*Bacteroidota*, que terminan alrededor de una cuarta parte de sus genes en UGA
de todos modos.

Y de ahí sale la crítica más concreta: su prueba exigía que **al menos el 4%** de
los genes ordinarios del cóntigo terminaran en UGA. El fondo del hospedero es
siete veces esa cifra. Un umbral del 4% en un organismo que ya va en 27% no puede
descartar casi nada, así que la prueba pasa por construcción, no por evidencia.

## Lo que sí sale limpio: la composición de bases

En los hospederos ricos en GC, los marcos ricos en UGA tienen el GC de tercera
posición mucho más bajo que sus vecinos: 0.214–0.440 contra 0.446–0.865, con
caídas de 0.194 a 0.486 en los cuatro loci elegibles. El catálogo da 0.24–0.46
contra 0.60–0.69. Se reproduce. En el único hospedero con GC bajo (0.405) la
caída es de 0.116 y no alcanzaría el umbral, lo que concuerda con que ellos
acoten la afirmación a «hospederos ricos en GC».

## Qué queda fuera de alcance

Todo lo que necesita GTDB y DIAMOND: la glicina de consenso en los alineamientos
(82 de 175 posiciones), el homólogo más cercano, el CGA leído como triptófano, el
dN/dS, y los 2,001 ARNt sobre todo el INSDC. Nada de eso se confirma ni se refuta
aquí. La parte central de la conjetura —que UGA se lea como glicina— vive en esos
alineamientos, así que **este veredicto habla del locus, no de la lectura del
codón**.
