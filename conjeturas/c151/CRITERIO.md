# Criterio — conjetura 151 (pre-registro real)

> **Escrito ANTES de correr el análisis y subido en su propio commit.** Al escribirlo no he
> ejecutado nada de lo que describe: no sé en cuántos genomas aparece o falta el gen.
> Lo único que ya consulté es cuántos ensamblados existen en NCBI por linaje, para saber si
> la réplica cabe aquí: *Candidatus* Woykebacteria 24, *Candidatus* Katanobacteria 191,
> grupo Patescibacteria 10,915.

## Qué afirma el catálogo

El gen *dnaE* (polimerasa de familia C, la replicasa normal de las bacterias) no se detecta
en ninguno de 23 genomas de Woykebacterales ni en 147 de 149 genomas de Katanobacteria
fuera de un subgrupo que sí lo tiene, mientras que solo falta en 13 de 948 genomas de
linajes hermanos. En su lugar casi siempre hay una polimerasa corta de familia A, y en 104
de 114 especies esa polimerasa ocupa la posición entre *gatB* y *rplS* donde los parientes
llevan *dnaE*.

## Qué voy a hacer

1. **Genomas focales.** Todos los ensamblados de *Candidatus* Woykebacteria y *Candidatus*
   Katanobacteria que liste la API de NCBI Datasets, sin elegir a mano.
2. **Control.** 200 ensamblados del grupo Patescibacteria que no sean de esos dos linajes,
   tomados de la lista ordenada por accesión a paso fijo, sin elegir a mano.
3. **Filtro de completitud, que aquí es la trampa principal.** Un genoma incompleto puede
   "no tener" un gen solo porque le falta secuencia. Conservo únicamente los ensamblados
   con completitud de CheckM ≥ 90% según el informe de NCBI; si un ensamblado no la
   reporta, queda fuera. Reporto además la completitud media de focales y controles: si
   difieren mucho, el resultado no sirve aunque los conteos salgan.
4. **Búsqueda.** Proteínas con Prodigal (pyrodigal); dominios con pyhmmer y el umbral de
   recolección de cada perfil: PF07733 (DNA_pol3_alpha, familia C, *dnaE*) y PF00476
   (DNA_pol_A, familia A). Sin tocar umbrales después de ver resultados.

## Criterio, fijado ahora

- **Se reproduce** si *dnaE* falta en el 90% o más de los genomas focales que pasan el
  filtro, está presente en el 80% o más de los controles, y la completitud media de ambos
  grupos no difiere en más de 5 puntos.
- **Parcial** si la ausencia en los focales queda entre 60% y 90%, o si falta también en
  más del 20% de los controles, o si la diferencia de completitud pasa de 5 puntos.
- **No se reproduce** si *dnaE* aparece en más del 40% de los focales, o si falta en los
  controles con una frecuencia parecida a la de los focales, porque entonces la ausencia
  sería un artefacto de detección y no un rasgo del linaje.
- **No concluyente** si menos de 20 genomas focales pasan el filtro de completitud.

La parte del orden de genes (*gatB*–*rplS*) no entra en este veredicto: necesita anotar esas
dos posiciones y la dejo anotada como pendiente.

Pongo el umbral de control en 80% y no en el 98.6% implícito en "13 de 948" porque mi
muestra de control no es la suya y Prodigal más un solo perfil de Pfam detectan menos que su
combinación de perfiles de Pfam y TIGR. Si el contraste es real, debe sobrevivir a eso.
