# Criterio — conjetura 178, réplica a escala (pre-registro real)

> **Este archivo se escribe ANTES de correr el análisis y se sube en su propio commit.**
> Al momento de escribirlo no he ejecutado nada de lo que describe abajo: no sé cuántos
> genes RhuM voy a encontrar ni con qué frecuencia llevan el palíndromo. El commit anterior
> al del análisis es la prueba. Esta es la primera conjetura del repo que sigue la regla 1.

## Qué afirma el catálogo

En 8,594 genomas de bacterias y arqueas, un palíndromo de unos 27 pb aparece en una
posición característica de cada familia en el 71–86% de los genes RhuM, ORF6N y YhcG
(82% para RhuM), contra 1–2% de los genes de otras doce familias de reguladores. Al barajar
los codones sinónimos, la frecuencia cae del 77–89% al 2–9%, que es la prueba de que el
palíndromo no es un subproducto de la secuencia de la proteína ni del sesgo de codones.

## Qué voy a hacer

1. **Muestra de genomas.** Bajo ensamblados de bacterias y arqueas de la API de NCBI
   Datasets con una consulta documentada en el script (ensamblados de referencia, un
   número tope fijado de antemano en 300 por límite de disco). No elijo genomas a mano ni
   descarto ninguno después de verlo.
2. **Genes RhuM.** Predigo proteínas con Prodigal (pyrodigal) e identifico el dominio con
   el perfil de Pfam PF13310 usando pyhmmer con el umbral de recolección (gathering
   threshold) del propio perfil. No ajusto el umbral después.
3. **Palíndromo.** En la secuencia codificante de cada gen con dominio RhuM busco
   palíndromos perfectos con brazos de 13 pb o más que sean complemento inverso exacto, con
   cero o una base central sin aparear, en cualquier posición del gen. Registro también la
   posición en codones para ver si se concentra donde dice el catálogo.
4. **Control de barajado, que es la pieza que decide.** Barajo los codones sinónimos de cada
   gen RhuM, dejando intacta la proteína codificada y el uso de codones del gen, y vuelvo a
   buscar. 20 barajadas por gen.
5. **Control de familias.** Mido la misma frecuencia en todos los demás genes predichos de
   los mismos genomas, que hacen de las "otras familias" del catálogo.

## Criterio, fijado ahora

- **Se reproduce** si el palíndromo aparece en el 60% o más de los genes RhuM, el barajado
  de codones sinónimos lo baja por debajo del 20%, y los demás genes quedan por debajo del
  10%.
- **Parcial** si el barajado sí lo derrumba (prueba de que hay selección) pero la frecuencia
  en genes RhuM cae entre 30% y 60%, o si los demás genes quedan entre 10% y 30%.
- **No se reproduce** si la frecuencia en genes RhuM queda por debajo del 30%, o si el
  barajado de codones sinónimos no la baja, porque entonces el palíndromo sería un
  subproducto de la proteína y del uso de codones.

Pongo el umbral en 60% y no en 82% a propósito: mi muestra no es la suya, mi definición de
palíndromo perfecto es más estricta que "unos 27 pb", y uso Prodigal en vez de la anotación
de GTDB. Si el efecto es real debería sobrevivir a eso; si solo sobrevive afinando
parámetros, no era robusto.

**Qué haría que el resultado no valga:** si encuentro menos de 20 genes RhuM en la muestra,
el conteo no tiene suficiente base y lo reporto como no concluyente en vez de forzar un
veredicto.
