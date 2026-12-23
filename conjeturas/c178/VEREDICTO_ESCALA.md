# Conjetura 178 a escala — veredicto (23 dic 2026)

**Conjetura:** un palíndromo de unos 27 pb aparece en el 71–86% de los genes RhuM, ORF6N y
YhcG (82% para RhuM) contra 1–2% de otras familias, y barajar los codones sinónimos lo baja
del 77–89% al 2–9%.

**Veredicto, según el criterio pre-registrado en [CRITERIO_ESCALA.md](CRITERIO_ESCALA.md):
la frecuencia publicada NO se reproduce; la selección que la conjetura propone SÍ.** Las dos
cosas salen del mismo conteo y conviene no confundirlas.

> El criterio se subió en el commit `fbda814`, anterior al del análisis. Esta es la primera
> conjetura del repo con pre-registro de verdad.

## Análisis principal, el pre-registrado

300 genomas de referencia de bacterias y arqueas, proteínas con Prodigal, dominio RhuM con
el perfil PF13310 y su umbral de recolección, palíndromo perfecto con brazos de 13 pb.

| | Resultado |
|---|---|
| Genomas analizados | 300 (0 errores), 34 con al menos un gen RhuM |
| Genes RhuM | 55 (más de 20, así que el conteo es concluyente) |
| Con palíndromo perfecto | **4 (7.3%)**, contra el 82% publicado |
| Barajando codones sinónimos | **1 de 1,100 (0.09%)** |
| Resto de los genes de esos genomas | **999 de 1,103,000 (0.091%)** |

El umbral que fijé era 60% para reproducir y 30% para no reproducir: 7.3% queda muy por
debajo, así que la frecuencia no se reproduce con esta definición.

Y sin embargo, en el mismo conteo: los genes RhuM llevan el palíndromo **80 veces más
seguido** que el resto de los genes de los mismos genomas, y barajar los codones sinónimos
—que deja intacta la proteína y el uso de codones del gen— lo borra casi por completo. Eso
es exactamente lo que la conjetura predice y es lo que distingue un palíndromo seleccionado
de un subproducto de la secuencia de la proteína. Esa parte se sostiene.

## Análisis secundario, declarado como secundario

Si el 82% publicado descansa en una definición más floja que "palíndromo perfecto",
aflojarla debería recuperarlo. Barrí la definición recalculando el control de barajado en
cada ajuste, porque una definición tan floja que también encaja en secuencias barajadas ya
no mide nada:

| Brazos | Desajustes | Genes RhuM | Barajadas | Contraste |
|---|---|---|---|---|
| 13 pb | 0 | 7.3% | 0.0% | — |
| 13 pb | 1 | 29.1% | 0.7% | 42× |
| 12 pb | 1 | 36.4% | 1.5% | 24× |
| 12 pb | 2 | **74.5%** | 16.0% | 4.7× |
| 11 pb | 2 | **83.6%** | 39.3% | 2.1× |
| 10 pb | 2 | **87.3%** | 69.1% | 1.3× |

Hay definiciones que dan la frecuencia publicada, pero justo donde la frecuencia sube, el
control de barajado se cae: con brazos de 10 pb y dos desajustes el 87.3% parece perfecto y
no significa nada, porque el 69.1% de las secuencias barajadas también lo cumple. El punto
donde las dos cifras publicadas se parecen a la vez (77–89% con barajadas en 2–9%) no
aparece en ningún ajuste de mi barrido: lo más cercano, brazos de 12 pb con dos desajustes,
da 74.5% contra 16%.

## Qué concluyo

La parte interesante de la conjetura —que estos palíndromos están bajo selección y no son
un accidente de la proteína codificada— se sostiene con holgura y en cualquier ajuste
estricto. La cifra del 82% no la puedo reproducir, y no puedo decidir si se debe a que su
definición es más floja que la mía, a que su muestra de genomas es otra (GTDB contra
genomas de referencia de NCBI), o a que la cifra está inflada, **porque el catálogo describe
el palíndromo como "de unos 27 pares de bases" sin decir cuántos desajustes admite**. Con
esa descripción, la frecuencia no es reproducible por nadie. Es la segunda vez en este repo
que el problema no es el resultado sino que el método publicado no alcanza para
reimplementarlo: pasó igual con la corrección por hebra de la conjetura 177.

**Qué pediría a los autores:** la definición exacta del palíndromo (longitud mínima de brazo
y desajustes admitidos) y la lista de accesiones de los 8,594 genomas. Con esas dos cosas,
este conteo se cierra en media hora de CPU.

## Reproducir

```bash
pip install pyrodigal pyhmmer
curl -L -o PF13310.hmm.gz 'https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF13310/?annotation=hmm'
gunzip PF13310.hmm.gz
python3 escala.py accesiones.txt PF13310.hmm salida.jsonl 300   # ~35 min de CPU
python3 dump_rhum.py salida.jsonl PF13310.hmm rhum_cds.fna
python3 barrido_definicion.py rhum_cds.fna
```
