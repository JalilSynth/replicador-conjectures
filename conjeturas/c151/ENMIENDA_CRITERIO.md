# Enmienda al criterio de la conjetura 151 — antes de correr el análisis

> **Escrita y subida ANTES de correr nada**, igual que el criterio original. Sigo sin haber
> ejecutado la búsqueda de *dnaE*.

## Qué falló del criterio original

El criterio pre-registrado filtraba los genomas por completitud de CheckM según el informe
de NCBI, y dejaba fuera los que no la reportaran. Al consultar los informes resulta que
**ninguno de los 215 genomas la reporta**: 0 de 191 en Katanobacteria y 0 de 24 en
Woykebacteria. Aplicado al pie de la letra, el filtro deja cero genomas y el veredicto
tendría que ser "no concluyente" por un detalle de metadatos, no por la biología.

Esto importa de verdad y no es un tecnicismo: son genomas ensamblados de metagenoma, con
una mediana de 52 cóntigos en Katanobacteria y 97 en Woykebacteria. **Un gen puede faltar
solo porque al ensamblado le falta secuencia**, y esa es justo la explicación alternativa
que hay que descartar para que la conjetura signifique algo.

## Qué cambio, y por qué esto es honesto y no acomodar el resultado

Sustituyo el filtro de CheckM por una estimación propia de completitud, calculada igual para
los genomas focales y para los de control, con el mismo código y en la misma corrida:

- **Proxy de completitud** = fracción de 16 familias de proteínas ribosomales universales
  detectadas en el genoma (Pfam: L2 PF00181, L3 PF00297, L4 PF00573, L5 PF00281, L6 PF00347,
  L11 PF00298, L14 PF00238, L16 PF00252, L22 PF00237, L23 PF00276, S3 PF00189, S5 PF00333,
  S8 PF00410, S11 PF00411, S17 PF00366, S19 PF00203), con el umbral de recolección de cada
  perfil.
- **Filtro:** conservo los genomas con 13 o más de los 16 marcadores (≥ 81%).
- Reporto la media del proxy en focales y controles. Si difieren en más de 5 puntos, el
  veredicto baja a parcial, como ya decía el criterio original.

Lo que **no** cambio: los umbrales de veredicto (90% de ausencia en focales y 80% de
presencia en controles para reproducir; 60–90% o controles por encima de 20% para parcial;
más de 40% de presencia en focales para no reproducir; menos de 20 focales para no
concluyente), los perfiles de *dnaE* y de polimerasa de familia A, ni la forma de muestrear.

El proxy es más laxo que CheckM y puede dejar pasar genomas incompletos. Si eso ocurre, el
sesgo empuja hacia encontrar ausencias de *dnaE*, es decir **a favor** de la conjetura, así
que un resultado negativo bajo este filtro sería más fuerte, no más débil. Lo digo ahora,
antes de ver los números, para que no parezca una explicación inventada después.
