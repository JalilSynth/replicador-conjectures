# Diez conjeturas de Claude Conjectures, auditadas de forma independiente

Informe de resultados, 23 de diciembre de 2026.
Repositorio con el código, los criterios y los datos crudos de cada caso:
`conjeturas/<id>/`.

## Resumen

El 17 de diciembre de 2026 Anthropic publicó Claude Conjectures, un catálogo
abierto de 270 conjeturas de biología que agentes Claude obtuvieron de datos
públicos. Cada conjetura cita las accesiones que usó, así que es auditable desde
fuera. Este trabajo audita diez, escogidas por ser comprobables solo con
secuencias públicas, con implementaciones escritas desde cero a partir de la
descripción del método y con el criterio de éxito registrado antes del análisis.

El resultado por casos: **tres se reproducen**, **una se reproduce exacta**,
**cuatro salen parciales o mixtas**, **una no es comprobable con los recursos
públicos** y **una queda no concluyente**.

El resultado más útil no es ninguno de esos. Es que **en seis de los diez casos
lo que impidió cerrar la réplica no fue el resultado, sino que la descripción del
método no alcanza para reimplementarlo**. En cada uno falta un dato pequeño,
concreto y barato de publicar: una convención de signo, una longitud de ventana,
un umbral, el perfil de un dominio, el identificador de una proteína. Ninguno
requiere rehacer análisis; todos requieren una línea más en la página.

## Cómo se hizo

Las 270 conjeturas se parsearon del espejo público del catálogo y se triaron por
qué tipo de dato pide cada una: 260 citan al menos una accesión pública, 183 son
comprobables solo con ensamblados y 14 dependen de espectros de masas.

De cada conjetura auditada se escribió primero un archivo `CRITERIO.md` con los
umbrales que contarían como reproducción, **en un commit anterior al del
análisis**, de modo que el orden es verificable en el historial de git. Las cuatro
primeras del lote no cumplen esa regla y van marcadas como post hoc dentro de su
propio archivo; la regla se aplica desde la quinta en adelante.

El código se escribió desde la descripción publicada, sin copiar el del catálogo.
A los controles que cita el catálogo se añadieron controles propios: genomas,
posiciones o linajes que ellos no eligieron. Todo corre en CPU, sin GPU, con
`pyrodigal`, `pyhmmer`, perfiles de Pfam, genomas de NCBI Datasets y, en el
último caso, tRNAscan-SE con Infernal.

## Los diez casos

| Conjetura | Veredicto | Cifra que decide |
|---|---|---|
| 153, cicatriz de hipermutación en una diatomea | **Se reproduce** | 35.65% de ventanas contra 36% publicado; dos controles propios dan 0.00% |
| 65, motivos RSEΦR en proteínas grandes | **Se reproduce exacta** | 33 copias en la proteína citada; 187 contra 14 en el resto del proteoma |
| 151, replicación sin *dnaE* en Patescibacteria | **Se reproduce / parcial** | 24 de 24 sin *dnaE* en Woykebacteria, 86.8% en Katanobacteria, 6.8% en el control |
| 9, plantillas copiadas en una proteína de superficie | **Se reproduce la parte estructural** | 130 plantillas en 61 agrupaciones contra 137 y 60; 98.5% con marco abierto |
| 177, escalón de sesgo GC en arreglos de repetidos | **Parcial** | +0.157 contra +0.345 publicado; el orden de las categorías sí se reproduce |
| 178, palíndromos dentro del propio gen | **Mixta** | selección confirmada, 80× de enriquecimiento; frecuencia 7.3% contra 82% |
| 193, UGA leído como glicina | **Parcial** | ARNt supresor en 9 de 9 genomas; gen rico en UGA cerca en 5 de 9 contra 18 de 20 |
| 176, cajas de 10 pb en genes Fic de arqueas | **No concluyente** | 5 genes con el dominio en 834 genomas; su nota al pie sí se reproduce, 2.7× |
| 275, U32 en la síntesis de esteroles | **No comprobable** | 1.14× contra 68/3 publicado, porque U32 está en el 42.5% de los genomas sin ciclasa |

(La 178 se auditó dos veces: el ejemplo citado, que se confirma con un barrido
ciego, y la afirmación a escala sobre 300 genomas, que es la fila de arriba.)

## El hallazgo transversal

Seis de los diez casos se detuvieron en el mismo punto. En cada uno, el dato que
falta es este:

1. **177** — La corrección por hebra. El escalón de sesgo GC aparece o desaparece
   según cómo se traten los genes de la hebra retrasada, y la convención no está
   publicada. Volteando esos genes el efecto pasa de +0.157 a −0.06.
2. **178** — La definición de palíndromo. No hay ningún ajuste de longitud de
   brazo y de desajustes permitidos en el que las dos cifras publicadas (82% de
   los genes y el contraste contra el control) se cumplan a la vez. Con brazos de
   13 exactos sale 7.3%; con 10 y dos desajustes, 87.3%, pero el control sube a
   69.1%.
3. **275** — La delimitación del clado U32 y de las ciclasas de tipo esterol. Con
   PF01136 completa, la familia U32 aparece en el 42.5% de los genomas que no
   tienen ninguna ciclasa, así que el perfil mide el fondo, no la asociación.
4. **176** — El perfil del dominio β y la ventana corriente arriba. El único
   representante publicado está borrado de UniProt (se recuperó de UniParc) y la
   sub-afirmación reproducible solo se sostiene en ventanas de 100 pb, longitud
   que no está publicada.
5. **9** — La definición de horquilla y de sus controles. Un tallo de cinco pares
   con G·U permitido y un lazo de 35 a 65 nucleótidos lo cumple el 52.7% de las
   posiciones al azar del genoma, contra el 10–21% que reportan sus controles.
6. **193** — El gen «parecido a RNasa III» que define el locus. Con el dominio de
   Pfam no hay ninguno junto a ninguno de los nueve loci, aunque el mismo perfil
   encuentra la RNasa III verdadera del genoma a 77 kb.

Lo que estos seis casos tienen en común no es que las conjeturas sean falsas.
Tres de ellas tienen un efecto real que se puede medir y confirmar en la
dirección que dicen. Lo que tienen en común es que **la cifra concreta no se
puede volver a obtener** porque falta una decisión metodológica que el catálogo
no registra. Para un catálogo cuyo valor declarado es que otros lo revisen, ese
es el cuello de botella, y se arregla publicando esas decisiones.

## Controles que el catálogo no corrió

En cuatro casos un control propio cambió la lectura del resultado:

- **275**: en los 1,451 genomas sin ninguna ciclasa, la familia U32 está en el
  42.5%. Sin ese renglón, el 46.4% contra 40.8% parece una señal débil; con él se
  ve que es ruido de fondo.
- **151**: dentro de Katanobacteria, los genomas sin *dnaE* tienen la misma
  completitud que los que sí lo tienen (0.973 contra 0.974). Eso descarta que la
  ausencia del gen sea un artefacto de ensamblados incompletos, que era la
  objeción obvia.
- **193**: la fracción de genes que terminan en UGA en todo el genoma es
  0.165–0.319, igual que en la vecindad del locus. Su prueba contra contaminación
  exigía un 4%, siete veces por debajo del fondo del propio hospedero.
- **178**: barajar codones sinónimos conserva la proteína y el uso de codones y
  borra el palíndromo, lo que separa la selección sobre el ADN de cualquier
  explicación por composición.

También hay un hallazgo práctico menor pero molesto: en la **193**, cinco de los
nueve ensamblados semilla traen anotación pública hecha con tRNAscan-SE, y
**ninguno de los cinco anota el ARNt supresor** que es el centro de la conjetura.
Quien audite desde la anotación publicada obtiene cero; hay que volver a correr
el escaneo sobre el ADN.

## Límites de este trabajo

- Diez de 270. No es una muestra aleatoria: se eligieron las comprobables con
  secuencia, lo que sesga hacia conjeturas de genómica comparativa y deja fuera
  las que dependen de espectros, de lecturas crudas o de experimentos.
- Las cuatro primeras no tienen pre-registro real, y así se dice en su archivo.
- Varias conjeturas tienen una mitad que necesita lecturas crudas o GTDB y que no
  se puso a prueba. En la **9** y en la **193** esa mitad es justamente la
  afirmación central, de modo que el veredicto habla de la estructura, no del
  mecanismo.
- Un negativo aquí no significa que la conjetura sea falsa. Significa que no se
  pudo reproducir con lo publicado, que es una afirmación sobre el registro, no
  sobre la biología.

## Reproducir

```bash
pip install -r requirements.txt
python3 conjeturas/<id>/<script>.py
```

Los genomas se bajan por accesión de la API de NCBI Datasets y no se versionan
aquí. Cada análisis corre en minutos sobre CPU.

## Créditos

El catálogo Claude Conjectures es de Anthropic PBC. Aquí no se reproduce su texto
ni sus figuras: solo se citan las cifras necesarias para comparar. Las
implementaciones, los criterios, los controles añadidos y los errores son míos.
