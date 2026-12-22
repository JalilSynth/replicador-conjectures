# Conjetura 65 — re-conteo independiente (22 dic 2026)

**Conjetura:** "Motivos RSEΦR repetidos pueden marcar enlaces o sitios de corte por
proteasa en proteínas grandes de bacterias *Omnitrophales*" (genoma GCA_022711115.1).

**Veredicto: se reproduce, y de forma exacta.**

> El criterio con el que juzgo esto se escribió después de correr el análisis: ver
> [CRITERIO.md](CRITERIO.md). Lo que sí se puede verificar es que `rseor.py` no contiene
> ninguna cifra publicada ni el identificador de la proteína.

Predije las proteínas del ensamblado con Prodigal y conté coincidencias exactas de
RSE[AVILMFWYC]R con una expresión regular.

| Afirmación publicada | Mi re-conteo |
|---|---|
| La proteína de 11,695 residuos lleva 33 copias | **JAKLFP010000006.1_78: 11,695 residuos, 33 copias** |
| Nueve proteínas ricas acumulan 187 copias | **187** |
| El resto del proteoma, 14 copias | **14** |
| Promedio de 0.08 copias en 1,000 barajadas | **0.063** (máximo 2) |

Las cuatro cifras coinciden, y el identificador y la longitud de la proteína salen
idénticos sin haberlos buscado: esa proteína aparece al ordenar el proteoma por número de
copias. Son 2,098 proteínas predichas y 201 copias del motivo en total, así que el 93% de
las copias está en nueve proteínas.

**Un detalle que agrego:** la proteína más larga del genoma (14,634 residuos) tiene **una**
sola copia, y la más rica en el motivo (39 copias) no es la que cita el catálogo sino
JAKLFP010000005.1_165, de 10,099 residuos. Es decir que el motivo no es un simple efecto de
ser una proteína grande, lo que juega a favor de la conjetura en vez de en contra.

**Lo que no comprueba este paso:** si los motivos son sitios de corte o enlaces de fusión.
Los propios autores anotan que las secuencias no distinguen una cosa de la otra, y que las
secuencias parecidas a señal de exportación aparecen igual de seguido en genomas con y sin
el gen de la translocasa *tatC*, lo que juega en contra de leerlas como señales.

## Reproducir

```bash
pip install pyrodigal
python3 rseor.py GCA_022711115.1.zip   # bajado de NCBI Datasets
```
