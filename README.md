# Replicador — re-comprobación independiente de Claude Conjectures

El 17 de diciembre de 2026 Anthropic publicó [Claude Conjectures](https://conjectures.claude.com/):
270 conjeturas de biología que encontraron equipos de agentes Claude leyendo datos
públicos de genomas y proteínas. Ninguna está revisada por pares. Anthropic ofrece becas
para probarlas en laboratorio, pero una parte de la evidencia es puro cómputo sobre datos
públicos y se puede volver a correr hoy, sin laboratorio y sin presupuesto.

Eso hace este repo: vuelve a contar, desde cero y con los datos públicos citados, las
afirmaciones computacionales de las conjeturas, y publica el veredicto de cada una,
incluidos los casos donde no se reproduce.

**→ [INFORME.md](INFORME.md)**: el resumen de las diez conjeturas auditadas y el hallazgo
transversal, que es que en seis de diez lo que detuvo la réplica no fue el resultado sino
que el método publicado no alcanza para reimplementarlo.

## Cómo está organizado

```
triaje/      parse_catalogo.py  -> convierte el catálogo en tabla estructurada
             triaje.py          -> clasifica qué conjeturas son comprobables y con qué datos
             triaje_270.csv     -> la tabla de las 270
conjeturas/  una carpeta por conjetura, con su script y su veredicto
resultados/  los veredictos en Markdown
```

## Triaje de las 270

| | |
|---|---|
| Conjeturas en el catálogo | 270 (266 conjeturas, 4 ya con hallazgo) |
| Con al menos una accesión pública citada | 260 |
| Comprobables solo con secuencia (ensamblados, sin lecturas crudas ni espectros) | 183 |
| Que dependen de espectros de masas (fuera de alcance aquí) | 14 |

Las secciones del catálogo: editores de genes (60), códigos genéticos (44), splicing (43),
reordenamiento del genoma (33), ADN móvil (33), complejidad celular (33), animales y
humanos (21), dogma central (3).

## Reglas que sigo

1. **El criterio va antes, y se nota en el historial.** De cada conjetura se escribe qué
   contaría como reproducción y qué no, en `conjeturas/<id>/CRITERIO.md`, **en un commit
   anterior al del análisis**. Solo así cuenta como pre-registro: un criterio escrito
   después de ver el resultado se pudo acomodar al resultado.

   **Las cuatro primeras conjeturas de este repo no cumplen esa regla.** Sus criterios se
   escribieron después de correr los análisis, van marcados como post hoc dentro de cada
   archivo, y así hay que leerlos. La regla empieza a aplicarse a partir de ahí.
2. **Implementación independiente.** El código se escribe desde la descripción del método,
   no copiando el del catálogo.
3. **Controles propios.** Además de los controles que cita el catálogo, agrego genomas que
   el catálogo no menciona. El método de Anthropic reconoce que sus búsquedas fueron "sin
   ciego", así que el contraste tiene que sobrevivir a comparaciones que ellos no eligieron.
4. **Se publican los negativos.** Un conteo que no cuadra vale tanto como uno que sí.
5. **Alcance.** Solo análisis computacional de datos públicos. Nada de laboratorio, diseño
   de agentes patógenos, toxinas ni síntesis de genomas.

## Veredictos hasta ahora

| Conjetura | Qué afirma | Veredicto |
|---|---|---|
| [153](conjeturas/c153) | Hipermutación agotó los TA en dos quintas partes del genoma de una diatomea | **Se reproduce**: 35.65% de ventanas contra 36% publicado, y los controles que agregué dan 0.00% |
| [177](conjeturas/c177) | El sesgo GC escalona en arreglos de repetidos de una bacteria intestinal | **Parcial**: la dirección y el orden se reproducen, la magnitud sale cerca de la mitad |
| [65](conjeturas/c65) | Motivos RSEΦR repetidos en proteínas grandes de *Omnitrophales* | **Se reproduce exacta**: 33 copias en la proteína citada, 187 contra 14 en el resto del proteoma |
| [178](conjeturas/c178) | Miles de proteínas se unen a palíndromos dentro de su propio gen | **Mixto** (único con pre-registro real): la selección se confirma, los genes RhuM llevan el palíndromo 80× más seguido que el resto y barajar codones sinónimos lo borra; la frecuencia del 82% no se reproduce (7.3% con definición estricta) |
| [151](conjeturas/c151) | Algunas Patescibacteria replican sin *dnaE*, con una polimerasa de familia A | **Se reproduce** en Woykebacteria (24/24 sin *dnaE*, control 6.8%); **parcial** en Katanobacteria (86.8%), por un subgrupo que no puedo delimitar sin las asignaciones de GTDB |
| [275](conjeturas/c275) | Una proteína U32 sustituiría un paso con oxígeno en la síntesis de esteroles | **No comprobable con perfiles públicos**: 46.4% contra 40.8% (1.14×) en vez de 68% contra 3%, porque la familia U32 está en el 42.5% de las bacterias sin ninguna ciclasa |
| [176](conjeturas/c176) | Proteínas Fic de arqueas se unirían a su propio promotor por un dominio β | **No concluyente**: el dominio no es detectable con lo publicado (5 genes en 834 genomas). Sí se reproduce su propia nota al pie: los Fic sin dominio llevan cajas pareadas 2.7× más que genes al azar, pero solo en ventanas cortas |
| [9](conjeturas/c9) | Una bacteria intestinal variaría una proteína de superficie copiando decenas de plantillas guardadas | **Se reproduce la parte estructural**: 130 plantillas en 61 agrupaciones (publicado 137 y 60), 98.5% con marco abierto, extremos compartidos de 12 nt, y una sola plantilla dentro de un gen de 6,845 aa con péptido señal y ancla de membrana. Las horquillas no: su definición la cumple el 52.7% del genoma al azar |

| [193](conjeturas/c193) | Unos pocos genes de *Bacteroidota* leerían el codón de paro UGA como glicina | **Parcial**: el ARNt supresor está en los 9 genomas semilla y el modelo isotípico lo llama glicina en 7, pero el gen que define el locus no se identifica con perfiles públicos, el gen rico en UGA está cerca en 5 de 9 (ellos 18 de 20) y su prueba contra contaminación pone el listón en 4% cuando el fondo del hospedero es 27% |
Las cuatro primeras llevan su criterio marcado como post hoc, por la regla 1 de aquí abajo.

## Un patrón que ya aparece seis veces

En seis de las diez conjeturas revisadas el obstáculo no fue el resultado sino que **el
método publicado no alcanza para reimplementarlo**: la corrección por hebra de la
[177](conjeturas/c177), la definición de palíndromo de la [178](conjeturas/c178), la
definición del clado U32 y de las ciclasas de tipo esterol de la [275](conjeturas/c275),
el perfil del dominio β y la ventana corriente arriba de la [176](conjeturas/c176), y la
definición de horquilla y de sus controles de la [9](conjeturas/c9), y el gen tipo RNasa III
que define el locus de la [193](conjeturas/c193).
En los seis casos falta un dato pequeño y concreto —una convención, un umbral, un perfil,
una longitud de ventana— sin el cual el conteo no se puede repetir. Es la crítica más útil que se puede hacer desde
fuera, y se arregla publicando esos datos, no rehaciendo los análisis.

## Reproducir

```bash
pip install -r requirements.txt
python3 conjeturas/c153/scar.py <ensamblado.zip>        # descargado de NCBI Datasets
python3 conjeturas/c177/skew_fourfold.py <ensamblado.zip>

# Los análisis de c9 y c193 leen varios archivos descargados de una carpeta de
# trabajo. Por omisión usan la carpeta del propio script; para apuntar a otra:
REPL_WORK=/ruta/a/mi/carpeta python3 conjeturas/c9/analisis.py
```

Los genomas se bajan por accesión de la API de NCBI Datasets; no se versionan aquí.
Cada script corre en segundos sobre CPU, sin GPU.

## Nota sobre el historial

El 23 de diciembre de 2026 se reescribió el historial de este repo **solo para corregir la
autoría**: los 13 commits estaban firmados con un autor equivocado y llevaban líneas de
coautoría que no correspondían. La reescritura cambió autor, committer y esas líneas, y nada
más: el contenido de cada commit es idéntico y **las fechas originales se conservan**, que es
lo que importa aquí, porque la prueba de que un criterio se escribió antes de su análisis es
el orden de las fechas, no el identificador.

Lo que sí se perdió: los identificadores de commit cambiaron, así que las citas de hashes
que aparecen en los veredictos se actualizaron a los nuevos, y quien quiera comparar contra
la versión anterior ya no puede. Queda dicho aquí para que nadie tenga que deducirlo.

## Licencia y créditos

El código de este repo es mío. El texto y las figuras del catálogo son © Anthropic PBC y
no se reproducen aquí: solo se citan sus afirmaciones numéricas para comprobarlas. Los
datos de secuencia son de sus depositantes originales (NCBI, ENA, JGI y los estudios que
cada conjetura cita).
