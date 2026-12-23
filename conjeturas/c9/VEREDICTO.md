# Veredicto — conjetura 9: plantillas copiadas en una proteína de superficie

**Resultado: se reproduce la parte estructural; la parte de las horquillas no, y
la parte del copiado queda fuera de alcance.**

Criterio escrito y commiteado antes de bajar el genoma: `CRITERIO.md`, commit
`e238d99`. El código llegó después y el veredicto al final.

## Qué se midió

Solo el ensamblado público `GCA_910575705.1` del aislado MGBC000147: **11
cóntigos y 1,845,098 pb**, que es exactamente lo que el catálogo describe
(1.85 Mb en 11 cóntigos). No se usaron lecturas, así que **nada de lo que
sostiene el copiado mismo se puso a prueba**: ni las ~80 versiones del hueco en
el cultivo, ni los 153 de 161 fragmentos que cruzan el extremo 3', ni el sesgo de
adeninas, ni el dN/dS de 0.28–0.31. Esas afirmaciones no se confirman ni se
refutan aquí.

Las plantillas se buscaron **de cero**, porque el catálogo no publica la
secuencia de los dos extremos de 10 nt: se contaron los 10-meros de las dos
hebras, se tomaron los que aparecen 20 veces o más y se probaron todos los pares
separados de 150 a 300 nt. El par ganador resultó ser
`GCACGATTTC … AGCGTCCGGC` en la orientación codificante (en el escaneo aparece
como su complemento inverso).

## Resultados, criterio por criterio

| Criterio fijado de antemano | Umbral | Medido | Veredicto |
|---|---|---|---|
| 1. Número de plantillas | 122–152 | **130** | se reproduce |
| 1. Agrupaciones (≤2 kb) | 54–66 | **61** | se reproduce |
| 2. Marco de lectura abierto | ≥90% | **128/130 = 98.5%** | se reproduce |
| 3. Mediana del extremo compartido | 10–18 nt | **12 nt (5') y 12 nt (3')** | se reproduce |
| 4. Horquilla en las plantillas | ≥85% | **89.2%** | se cumple |
| 4. Los tres controles | ≤25% | **52.7%, 65.8% y 76.9%** | no se cumple |

Publicado: 137 plantillas, 60 agrupaciones, 133 de 137 marcos abiertos (97.1%),
extremos «sobre todo de 10 a 18 nt», al menos 125 de 137 con horquilla (91%)
contra 10–21% de los controles.

Las 130 plantillas se reparten en cuatro cóntigos: 105, 13, 8 y 4. Mi conteo
queda 5% abajo del suyo, lo que cabe esperar si ellos admitieron algún
desajuste en los 10-meros y yo exigí coincidencia exacta.

### El hueco y el gen que lo contiene

De las 130 plantillas, **exactamente una** cae dentro de un gen largo: la de
`CAJTFG010000003.1:195911-196137`, de **226 nt**, dentro de un gen de **6,845
aminoácidos**. El catálogo da 229 nt para el hueco. Que una sola de las 130
copias esté dentro de un gen, y las otras 129 sueltas, es justo la arquitectura
de «sitios de almacenamiento más un hueco» que describen.

Que ese gen sea de superficie no lo dicen mis criterios, pero sale del propio
gen sin pedirle nada a nadie: empieza con un péptido señal de Gram positiva
(`MKKFMPKILFAMAMLVGGTFVLQT…`, región hidrofóbica y sitio de corte) y termina con
un ancla de membrana (`…ALIALATLLLLLLLIFLKKKKEEDEE`), cola de carga positiva
incluida. No tiene motivo LPXTG, así que es una proteína anclada a membrana, no
anclada a pared por sortasa.

### La transcriptasa inversa y su socio

Hay **una sola** transcriptasa inversa en el genoma (PF00078, 413 aa,
`CAJTFG010000002.1:179009-180247`, 59.1 bits) y su **motivo catalítico está
intacto**: `IKYYIRYMDDMVLI`, con el YMDD entero. A **13 pb** de su extremo, en la
misma hebra, hay un gen de 140 aa que la familia bAvd (PF22296) reconoce con
**E = 3.7e-13 y 36.2 bits**. Aquí hay un matiz que conviene decir: el umbral de
confianza de la propia Pfam para esa familia es de 40 bits, así que el gen queda
**3.8 bits por debajo**. Por posición y por parecido es el socio Avd; por el
criterio estricto de Pfam, no llega. La plantilla más cercana a la transcriptasa
está a 21,593 pb.

### Las horquillas

Aquí la conjetura no se sostiene como está publicada, y el problema no es el
resultado sino la definición. Su regla es «un tallo de cinco pares de bases (se
permite G·U) que sigue directamente a una plantilla y encierra de 35 a 65
nucleótidos». Un tallo de cinco pares con G·U permitido y un lazo que puede medir
cualquier cosa entre 35 y 65 es un objeto muy barato: cualquier tramo de ADN lo
tiene casi siempre. Medido con tres controles propios:

| | tallo empieza a ≤5 nt | tallo empieza en el nt siguiente |
|---|---|---|
| Plantillas (aguas abajo) | **89.2%** (116/130) | **76.9%** (100/130) |
| (a) Barajado conservando dinucleótidos, ×10 | 65.8% (856/1300) | 29.2% (380/1300) |
| (b) Mismo largo aguas arriba de la plantilla | 76.9% (100/130) | 30.8% (40/130) |
| (c) 1,000 posiciones al azar del genoma | 52.7% (527/1000) | 16.1% (161/1000) |

La dirección del efecto **sí** está: las plantillas llevan horquilla más seguido
que cualquiera de los tres controles, en las dos variantes. Pero el 10–21% que
ellos reportan para los controles solo lo alcanza uno de mis tres controles y
solo en la variante estricta (16.1% del azar genómico), y en esa misma variante
las plantillas dan 76.9%, no el 91% publicado. **No hay una lectura de su
definición en la que las dos cifras publicadas se cumplan a la vez.** Lo que
falta de su parte es pequeño y concreto: si el tallo tiene que empezar en el
nucleótido inmediato o puede correrse, y cómo se armaron los controles
«barajados o tomados de aguas arriba o de otro lugar del genoma», que son tres
controles distintos con tres tasas distintas.

## Qué queda abierto

- Todo el argumento del copiado, que necesita las lecturas del cultivo
  (ERR2868779) y de los intestinos. Es la mitad de la conjetura y no está
  probada aquí.
- La selección purificadora (dN/dS 0.28–0.31) entre plantillas emparentadas.
- Si la secuencia exacta de sus dos extremos de 10 nt explica las 7 plantillas de
  diferencia.
