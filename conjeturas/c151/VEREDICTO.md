# Conjetura 151 — censo independiente (23 dic 2026)

**Conjetura:** algunas Patescibacteria replican su cromosoma con una polimerasa de familia A
en vez de *dnaE*, la replicasa normal de las bacterias. El catálogo afirma que *dnaE* no se
detecta en ninguno de 23 genomas de Woykebacterales ni en 147 de 149 de Katanobacteria
(fuera de un subgrupo que sí lo tiene), contra 13 de 948 genomas de linajes hermanos.

**Veredicto: se reproduce en Woykebacteria; parcial en Katanobacteria, y la razón del
"parcial" es un subgrupo que no puedo delimitar, no un desacuerdo con el conteo.**

> Criterio pre-registrado en [CRITERIO.md](CRITERIO.md) (commit `4a54224`) y
> [ENMIENDA_CRITERIO.md](ENMIENDA_CRITERIO.md) (commit `6e01353`), ambos anteriores al
> análisis. La enmienda fue necesaria porque NCBI no reporta completitud de CheckM para
> ninguno de estos 215 genomas.

## Resultado

415 genomas: los 24 de *Candidatus* Woykebacteria y los 191 de *Candidatus* Katanobacteria
que lista NCBI, más 200 del grupo Patescibacteria tomados a paso fijo de la lista ordenada.
Proteínas con Prodigal, dominios con pyhmmer al umbral de recolección de cada perfil.

| | Woykebacteria | Katanobacteria | Control (hermanos) |
|---|---|---|---|
| Genomas | 24 | 191 | 200 |
| Pasan el filtro (≥13 de 16 marcadores) | 24 | 182 | 191 |
| **Sin *dnaE*** | **24/24 = 100%** | **158/182 = 86.8%** | **13/191 = 6.8%** |
| Con polimerasa de familia A | 23/24 = 95.8% | 157/182 = 86.3% | 135/191 = 70.7% |
| Proxy de completitud medio | 0.964 | 0.973 | 0.989 |
| Cóntigos (mediana) | 46.5 | 36 | 13 |

Contra los umbrales que fijé de antemano: ausencia del 90% o más en los focales, presencia
del 80% o más en los controles, y diferencia de completitud de menos de 5 puntos.

- **Woykebacteria cumple los tres**: 100% de ausencia, control con *dnaE* presente en 93.2%,
  diferencia de completitud de 2.5 puntos.
- **Katanobacteria se queda en 86.8%**, dentro de la banda de "parcial" (60–90%) que yo
  mismo fijé. Pero el catálogo excluye explícitamente un subgrupo que sí lleva *dnaE*, y mi
  conteo lo incluye porque no tengo las asignaciones de linaje de GTDB para delimitarlo.
  Los 24 genomas con *dnaE* encajan en tamaño con ese subgrupo. Dicho de otro modo: para
  pasar de 86.8% a su 98.7% haría falta quitar justo los genomas que tienen el gen, y eso no
  se puede hacer sin caer en circularidad. Lo dejo en parcial a propósito.

## El control que de verdad importaba

La explicación alternativa obvia es que a estos genomas, ensamblados de metagenoma, les
falte secuencia y por eso les "falte" el gen. No es el caso:

- Los Katanobacteria **sin** *dnaE* tienen un proxy de completitud de 0.973 y los que **sí**
  lo tienen, 0.974. Prácticamente idénticos, así que dentro del mismo linaje la ausencia no
  se explica por incompletitud.
- La diferencia de completitud entre focales y controles es de 1.6 a 2.5 puntos, muy por
  debajo del límite de 5 que había fijado.
- Los focales están más fragmentados que los controles (36–46 cóntigos contra 13), y aun así
  conservan 16 de 16 marcadores ribosomales en promedio, que es lo que mide si falta
  secuencia codificante.

Y el dato que más me convence: en los mismos genomas donde falta *dnaE* sigue habiendo una
polimerasa de familia A en el 86–96% de los casos. Una pérdida por ensamblado incompleto no
tendría por qué respetar un gen y borrar el otro.

## Lo que no comprueba

La parte del orden de genes (que la polimerasa de familia A ocupa la posición entre *gatB* y
*rplS* donde los parientes llevan *dnaE*) no entra en este veredicto: necesita anotar esas
dos posiciones y queda pendiente. Y como anotan los propios autores, que el gen esté ahí no
prueba que la enzima replique el cromosoma: podría ser una Pol I corriente.

## Reproducir

```bash
pip install pyrodigal pyhmmer
# perfiles de Pfam desde InterPro: PF07733, PF00476 y los 16 marcadores de la enmienda
python3 censo_dnae.py accs.tsv pfam/ censo.jsonl    # ~10 min de CPU para 415 genomas
```
