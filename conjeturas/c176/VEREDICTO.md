# Conjetura 176 — censo independiente (23 dic 2026)

**Conjetura:** en arqueas, dos cajas idénticas de 10 pb preceden al 53% de los genes Fic que
llevan un dominio β pequeño, contra el 27% de los Fic sin él y el 9% de genes al azar.

**Veredicto: no concluyente para la afirmación principal, por la regla de tamaño mínimo que
fijé de antemano. Pero una de las sub-afirmaciones del catálogo sí se reproduce.**

> Criterio en [CRITERIO.md](CRITERIO.md) y [ENMIENDA_CRITERIO.md](ENMIENDA_CRITERIO.md),
> ambos subidos en commits anteriores a su análisis.

## Lo que salió

834 genomas de referencia de arqueas, 0 errores. Dos intentos de detectar el dominio:

1. **Con el perfil PF20586 (DUF6788):** cero genes Fic con dominio. El perfil no da un solo
   acierto en esos genomas.
2. **Con el representante publicado** (A0A849QMJ7, borrado de UniProt y recuperado de
   UniParc como UPI0019F53AFF, 57 residuos), por búsqueda phmmer: **5 genes Fic con
   dominio**, en 4 genomas.

Mi umbral de "no concluyente" era menos de 30. Con 5 genes, cualquier porcentaje que
reportara sería ruido, así que no reporto ninguno: los 5 dieron cero cajas pareadas, y con
n=5 eso no distingue nada.

## Por qué no se puede, y es un resultado en sí mismo

El catálogo dice, en su propio texto, que **entre las 27,408 familias de Pfam que probaron,
el dominio "coincidió solamente con DUF6788 y el extremo N de las transposasas IS1634"**.
Coincidir no es ser: DUF6788 es el pariente más cercano del dominio en Pfam, no un detector
suyo. Ellos lo encontraron con 150 secuencias propias del dominio, que no publicaron como
perfil ni como alineamiento. Su censo cubrió 9,468 genomas de arqueas de GTDB, en su mayoría
ensamblados de metagenoma; los 834 de referencia de NCBI son organismos cultivados, otra
población.

Con lo publicado, entonces, un tercero puede detectar 5 copias donde ellos detectaron miles.
No es que la conjetura falle: es que no hay con qué probarla.

## La sub-afirmación que sí se reproduce

El catálogo anota como limitación propia que "los genes Fic de arqueas sin el dominio tenían
las cajas tres veces más seguido que genes al azar". Eso lo puedo medir, porque genes Fic sin
dominio hay 856:

| Ventana | Genes Fic sin dominio | Genes al azar | Razón |
|---|---|---|---|
| 100 pb | 75/855 = **8.8%** | 274/8,308 = **3.3%** | **2.7×** |
| 200 pb | 141/851 = 16.6% | 909/8,297 = 11.0% | 1.5× |
| 300 pb | 186/851 = 21.9% | 1,741/8,289 = 21.0% | 1.04× |

A 100 pb sale 2.7 veces, que es la cifra que ellos anotan. Y se ve con claridad por qué la
ventana importa: a 300 pb el efecto desaparece, porque en 300 pb de ADN cualquier gen tiene
un 10-mero repetido por azar. La ventana no está publicada. Como había dejado escrito que
si la conclusión cambiaba entre ventanas lo diría, lo digo: **esta sub-afirmación solo se
sostiene con ventanas cortas**, y quien quiera repetirla necesita que se publique cuál usaron.

## Dos cosas concretas que haría falta publicar

1. El alineamiento o el perfil del dominio β, o las 150 secuencias con las que lo buscaron.
2. La longitud de la ventana corriente arriba en la que cuentan las cajas.

También vale anotar que el representante que sí publican, A0A849QMJ7, ya está borrado de
UniProt por no pertenecer a un proteoma de referencia. Sigue en UniParc, pero un enlace que
muere en un año no es una referencia reproducible.

## Reproducir

```bash
pip install pyrodigal pyhmmer
# la secuencia del dominio: https://rest.uniprot.org/uniparc/search?query=A0A849QMJ7
DOMAIN_QUERY=dominio.fasta python3 cajas_fic.py arch_accs.txt pfam/ censo.jsonl
```
