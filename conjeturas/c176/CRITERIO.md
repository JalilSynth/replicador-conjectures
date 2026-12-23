# Criterio — conjetura 176 (pre-registro real)

> **Escrito ANTES de correr el análisis y subido en su propio commit.** No he ejecutado nada
> de lo que describe. Lo ya consultado es solo qué perfiles de Pfam existen y cómo se llaman:
> el dominio β descrito encaja con PF20586 (DUF6788, "dominio de función desconocida",
> pequeño y presente en nucleotidiltransferasas y proteínas Fic, tal como lo describe el
> catálogo), y las proteínas Fic son PF02661 (familia Fic/DOC).

## Qué afirma el catálogo

En arqueas, dos cajas idénticas de 10 pb preceden al 53% de los genes Fic que llevan ese
dominio β, contra el 27% de los genes Fic que no lo llevan y el 9% de genes al azar,
promediando por género. La interpretación es que la proteína se une a su propio promotor.

Esta conjetura me interesa porque **su definición sí es concreta**: "dos secuencias
idénticas de 10 pb". Después de tres fichas donde el método publicado no alcanzaba para
reimplementar el conteo, quiero ver si una afirmación bien especificada se sostiene.

## Qué voy a hacer

1. **Muestra:** los 834 ensamblados de referencia de arqueas de la API de NCBI Datasets, sin
   elegir a mano.
2. **Genes:** proteínas con Prodigal; búsqueda con pyhmmer al umbral de recolección de cada
   perfil. Gen Fic = tiene PF02661. Con dominio = además tiene PF20586 en la misma proteína.
3. **Cajas:** en la región **200 pb** corriente arriba del inicio del gen, busco un 10-mero
   exacto que aparezca dos veces sin solaparse. La longitud de la ventana no está publicada,
   así que la fijo aquí en 200 pb y además reporto 100 y 300 pb como análisis de
   sensibilidad declarado, no para escoger el que más convenga.
4. **Controles:** genes Fic sin el dominio, y genes al azar del mismo genoma, tomados en el
   mismo número y con la misma ventana.
5. Promedio por genoma, no por gen, para que un genoma con muchos genes Fic no domine.

## Criterio, fijado ahora

- **Se reproduce** si las cajas pareadas preceden al 40% o más de los genes Fic con dominio,
  la razón contra los genes Fic sin dominio es de 1.5 veces o más, y los genes al azar
  quedan por debajo del 20%.
- **Parcial** si esa razón está entre 1.2 y 1.5 veces en la dirección publicada.
- **No se reproduce** si la razón es menor que 1.2 o va al revés.
- **No concluyente** si encuentro menos de 30 genes Fic con dominio en toda la muestra.

Y una condición que vale para los tres resultados: si la conclusión cambia de signo entre
las ventanas de 100, 200 y 300 pb, el veredicto baja a parcial y lo digo, porque entonces el
resultado dependería de un parámetro que nadie publicó.

**Lo que este análisis no puede decir**, igual que anotan los autores: que el dominio se una
a esas cajas o que reprima su propio gen. Solo cuenta coincidencias de secuencia.
