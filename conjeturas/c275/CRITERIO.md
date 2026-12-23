# Criterio — conjetura 275 (pre-registro real)

> **Escrito ANTES de correr el análisis y subido en su propio commit.** No he ejecutado nada
> de lo que describe. Lo único ya consultado son los nombres de los perfiles de Pfam, para
> saber que existen: PF13249 (SQHop_cyclase_N), PF13243 (SQHop_cyclase_C), PF08491 (SE,
> escualeno epoxidasa) y PF01136 (Peptidase_U32).

## Qué afirma el catálogo

Entre genomas bacterianos que llevan una ciclasa de tipo esterol (de oxidoescualeno) pero
ninguna epoxidasa conocida, un clado de la familia U32 aparece en 46 de 68 (68%). En cambio,
entre genomas que llevan ciclasa **y** epoxidasa, ese clado aparece en solo 33 de 996 (3%).
El patrón se repite en genomas más nuevos: 49 de 86 (57%) sin epoxidasa contra 16 de 1,233
(1%) con ella. La interpretación propuesta es que la proteína U32 sustituye un paso que
normalmente necesita oxígeno.

## Qué voy a comprobar, y qué NO

Pruebo **una versión más gruesa** de la afirmación, y lo digo antes de ver resultados porque
cambia cómo hay que leer el veredicto:

- No puedo aislar "el clado U32" que ellos definieron: uso toda la familia Peptidase_U32
  (PF01136), que es más amplia y está presente en muchas bacterias. Esto **diluye** el
  contraste.
- No puedo separar ciclasas de tipo esterol de las de tipo hopanoide: el perfil de Pfam
  (PF13249/PF13243) cubre ambas. Esto mete en la muestra genomas de hopanoides que nunca
  tendrían epoxidasa, y **también diluye** el contraste, probablemente en la dirección de
  inflar el brazo "sin epoxidasa".

O sea que mi prueba es conservadora para la conjetura en un sentido y generosa en otro. Si
el contraste publicado (68% contra 3%) es grande y real, debería asomar aun así; si no
asoma, lo honesto será decir que con perfiles públicos no se puede ver, no que la conjetura
sea falsa.

## Procedimiento

1. **Muestra:** los 1,834 ensamblados de referencia de bacterias y arqueas que ya tengo
   listados de la API de NCBI Datasets (`filters.reference_only=true`), sin elegir a mano.
2. **Búsqueda:** proteínas con Prodigal, dominios con pyhmmer al umbral de recolección de
   cada perfil. Ciclasa = PF13249 o PF13243; epoxidasa = PF08491; U32 = PF01136.
3. **Comparación:** entre los genomas con ciclasa, frecuencia de U32 en los que no tienen
   epoxidasa contra los que sí.
4. Reporto además el proxy de completitud de los 16 marcadores ribosomales, igual que en la
   conjetura 151, para descartar que las ausencias sean falta de secuencia.

## Criterio, fijado ahora

- **Se reproduce** si U32 aparece en el 40% o más de los genomas con ciclasa y sin
  epoxidasa, en el 15% o menos de los que tienen ambas, y el enriquecimiento es de 3 veces o
  más.
- **Parcial** si el enriquecimiento está entre 1.5 y 3 veces en la dirección publicada.
- **No se reproduce** si el enriquecimiento es menor a 1.5 veces o va al revés.
- **No concluyente** si quedan menos de 10 genomas en el brazo sin epoxidasa o menos de 20
  en el brazo con epoxidasa: con menos que eso el porcentaje no significa nada.

Los umbrales son más laxos que las cifras publicadas (68% contra 3%, o sea 20 veces) justo
por la dilución que expliqué arriba.
