# Conjetura 275 — censo independiente (23 dic 2026)

**Conjetura:** un clado de la familia U32 aparece en el 68% de los genomas bacterianos que
tienen ciclasa de oxidoescualeno pero ninguna epoxidasa conocida, contra el 3% de los que
tienen ambas, y podría ser la enzima que falta.

**Veredicto: no se puede comprobar con perfiles públicos. No es lo mismo que decir que sea
falsa, y la diferencia es el resultado principal de esta ficha.**

> Criterio pre-registrado en [CRITERIO.md](CRITERIO.md) (commit `8085165`), anterior al
> análisis. Ahí ya quedó escrito que esta era una versión más gruesa de la afirmación y
> por qué.

## Resultado

1,834 genomas de referencia de bacterias y arqueas, 0 errores, 1,830 pasan el filtro de
completitud. Proteínas con Prodigal, dominios con pyhmmer al umbral de recolección de cada
perfil: ciclasa PF13249/PF13243, epoxidasa PF08491, familia U32 PF01136.

| Grupo | Genomas | Con U32 | |
|---|---|---|---|
| Con ciclasa, **sin** epoxidasa | 276 | 128 | **46.4%** |
| Con ciclasa, **con** epoxidasa | 103 | 42 | **40.8%** |
| **Sin ciclasa** (referencia que agregué) | 1,451 | 617 | **42.5%** |

Enriquecimiento: **1.14 veces**, contra las 20 veces implícitas en el 68% frente al 3%
publicados. Mi umbral de "no se reproduce" era menos de 1.5 veces, así que cae ahí.

La completitud media es 0.998 en los dos brazos, de modo que esto no se explica por
ensamblados incompletos.

## Por qué esto no refuta la conjetura

El renglón que agregué por mi cuenta es el que lo explica: en los genomas que **no tienen
ninguna ciclasa**, la familia U32 aparece en el 42.5%. Es decir que PF01136 es una familia
común, presente en cuatro de cada diez bacterias, tengan lo que tengan que ver con
esteroles. Con un perfil tan amplio, cualquier señal de un clado concreto queda enterrada:
los tres grupos salen al mismo nivel porque estoy midiendo el ruido de fondo de la familia,
no el clado del que habla la conjetura.

Esto estaba anticipado en el criterio, no es una excusa inventada después: ahí escribí que
no podía aislar el clado U32 ni separar ciclasas de esterol de las de hopanoide, y que si el
contraste no asomaba, lo honesto sería decir que con perfiles públicos no se puede ver. Es
lo que pasó. Los 379 genomas con "ciclasa" de mi censo son en su gran mayoría de tipo
hopanoide, que no necesitan epoxidasa, así que mi brazo "sin epoxidasa" (276 genomas) no es
el mismo conjunto que el suyo (68 genomas).

## Qué haría falta para cerrarla

Dos cosas que el catálogo no publica:

1. **El perfil o la definición del clado U32.** Sin eso, "la familia U32" es demasiado
   amplia para medir nada: está en el 42.5% de las bacterias.
2. **Cómo distinguen ciclasas de tipo esterol de las de tipo hopanoide.** Mencionan cuatro
   residuos del sitio activo conservados en el 95–100% de 66 ciclasas, pero no cuáles ni en
   qué posiciones del alineamiento.

Con esas dos cosas, el censo se rehace en una hora de CPU con este mismo código.

**Es la tercera vez en siete conjeturas que el obstáculo no es el resultado sino que el
método publicado no alcanza para reimplementarlo** (las otras: la corrección por hebra de la
177 y la definición de palíndromo de la 178). Eso ya no es una casualidad de una ficha: es
un patrón del catálogo, y es la crítica más útil que puedo ofrecer desde fuera.

## Reproducir

```bash
pip install pyrodigal pyhmmer
# perfiles PF13249, PF13243, PF08491, PF01136 y los 16 marcadores, desde InterPro
python3 censo_esterol.py accesiones.txt pfam/ censo.jsonl   # ~1 h repartido en 4 procesos
```
