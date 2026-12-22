# Conjetura 177 — re-conteo independiente (22 dic 2026)

**Conjetura:** "Más allá de los orígenes de replicación, el sesgo GC puede marcar arreglos
de repetidos y rupturas de alineamiento en una bacteria intestinal"
(*Spyradenecus* sp045613865, GCA_045613865.1).

**Veredicto: parcial.** La dirección y el orden del efecto se reproducen; la magnitud sale
cerca de la mitad de la publicada, y no logro reproducir la corrección por hebra a partir
de la descripción.

## Lo que sale

El ensamblado cuadra con lo descrito: 1,910,889 pb en 34 cóntigos. Mi detector encuentra
75 sitios de arreglo (el catálogo reporta 52, de los cuales 41 medibles), así que mi
criterio es más permisivo y eso diluye las medias.

Sesgo GC en posiciones cuádruplemente degeneradas, genes predichos con Prodigal:

| | Publicado | Mi re-conteo |
|---|---|---|
| Escalón medio en arreglos | +0.345 | **+0.157** |
| Fracción con escalón > 0.3 | 51% de 45 sitios | **36.4% de 55 sitios** |
| Arreglos largos (≥4 unidades) | +0.47 | **+0.26** |
| Arreglos cortos | ~+0.17 | **+0.065** |
| Regiones control | −0.089, 25–33% por encima de 0.3 | **−0.147, 6.1%** |

Y con sesgo crudo sobre toda la secuencia, sin predicción de genes: arreglos +0.083,
controles −0.078.

## Lo que esto quiere decir

A favor de la conjetura: el escalón existe, es positivo en los arreglos y negativo en los
controles, y los arreglos largos escalonan más que los cortos, que es el patrón publicado.
Eso no es poca cosa, porque el orden entre arreglos largos y cortos no se obtiene por azar.

En contra: con mi implementación el efecto es aproximadamente la mitad. Hay dos
explicaciones que no puedo separar todavía. Una es que mi detector marca 75 sitios en vez
de 52 y mete arreglos débiles que bajan la media. La otra es que ellos filtran a genes con
coincidencia en Pfam-A y yo no, lo que les deja un subconjunto de regiones mejor anotadas.

**Un resultado que no esperaba:** cuando corrijo por la hebra de cada gen volteando las
bases de los genes en la hebra menos, el escalón desaparece (media −0.06, controles
−0.004). No lo presento como refutación, porque esa no es necesariamente la corrección que
ellos aplicaron: voltear las bases mide el sesgo en el marco de transcripción y borra por
construcción cualquier señal ligada a la replicación. La descripción publicada dice
"corregido por la hebra de cada gen" sin precisar la convención, y con eso no se puede
reimplementar. **Esto es una petición concreta de método, no una objeción al resultado.**

**Sobre su propia limitación:** medí el salto de sesgo entre los extremos de cóntigo, que
no tienen repetidos. El salto absoluto medio ahí es 0.214, mayor que el escalón medio en
los arreglos. Coincide con lo que los autores anotan como análisis exploratorio, y es la
razón principal para no leer este resultado como evidencia de que los arreglos causen el
escalón.

## Reproducir

```bash
pip install pyrodigal
python3 skew_fourfold.py GCA_045613865.1.zip   # bajado de NCBI Datasets
python3 skew_raw.py       GCA_045613865.1.zip
```
