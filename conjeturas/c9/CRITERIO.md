# Criterio para la conjetura 9 — plantillas copiadas en una proteína de superficie

**Escrito antes de bajar el genoma y antes de correr cualquier análisis.** Este
archivo se commitea solo, en un commit anterior al del código y al del veredicto.

## Qué afirma el catálogo

Que el aislado de Erysipelotrichaceae de intestino de ratón MGBC000147
(ensamblado GCA_910575705.1, 1.85 Mb en 11 cóntigos) guarda **137 plantillas**
de ~220 nt en **60 agrupaciones**, que comparten dos extremos con un "hueco"
(*slot*) dentro de un gen de proteína de superficie; que **133 de las 137** son
marcos de lectura abiertos del mismo segmento de esa proteína; que los extremos
compartidos miden **sobre todo de 10 a 18 nt**; y que **al menos 125 de las 137**
llevan detrás una horquilla, contra solo **10–21%** de las secuencias de control.

Su método, tal como lo publican: «programas propios encontraron las plantillas
(de unos 220 nucleótidos) buscando sus dos extremos compartidos de 10
nucleótidos, y extremos barajados sirvieron de control. Plantillas a menos de
2 kb una de otra se contaron como una sola agrupación. Una horquilla se definió
como un tallo de cinco pares de bases (se permite G·U) que seguía directamente a
una plantilla y encerraba de 35 a 65 nucleótidos.»

## Qué voy a medir

Solo con el ensamblado público. No uso lecturas, así que **no pruebo nada de la
parte de copiado** (ni la exactitud, ni las ~80 versiones en el cultivo, ni el
adenina-sesgo): esa parte queda fuera de alcance y así se dirá en el veredicto.

Ellos no publican la secuencia de los dos extremos de 10 nt, así que los busco de
cero: cuento todos los 10-meros del genoma y sus dos hebras, me quedo con los que
aparecen **20 veces o más** (en 1.85 Mb lo esperado por azar es ~0.003), y
considero unidad candidata todo par de esos 10-meros en la misma hebra separados
por **150 a 300 nt**, con el mismo 10-mero de inicio y el mismo de fin en todas.
De los pares posibles me quedo con el que produzca más unidades.

## Umbrales, fijados ahora

1. **Conteo de plantillas.** Se reproduce si encuentro de **122 a 152** unidades
   (137 ± 15) y de **54 a 66** agrupaciones fusionando las que estén a ≤2 kb.
   Parcial si quedo dentro de ±30% (96 a 178). Si no, no se reproduce.
2. **Marcos de lectura.** Se reproduce si **≥90%** de las unidades halladas se
   traducen sin codón de paro en un marco consistente (ellos dan 133/137 = 97%).
3. **Extremos compartidos.** Se reproduce si la mediana de la longitud del
   extremo idéntico (extendiendo el 10-mero mientras todas las copias coincidan)
   cae **entre 10 y 18 nt**.
4. **Horquillas.** Tallo de 5 pares consecutivos (AU, UA, GC, CG, **GU, UG**),
   que empieza a **≤5 nt** del final 3' de la plantilla y encierra **35 a 65 nt**.
   Reporto también la versión estricta (empieza exactamente en el nt siguiente).
   Se reproduce si **≥85%** de las plantillas la tienen y **los tres controles
   quedan en ≤25%**. Controles: (a) barajado de ese mismo tramo conservando
   dinucleótidos, 10 barajados por plantilla; (b) el tramo de igual largo
   *aguas arriba* de la plantilla; (c) 1,000 posiciones al azar del genoma.
5. **Mínimo para opinar.** Si el escaneo da menos de **30** unidades, el
   veredicto es *no concluyente* y no se reporta ningún porcentaje como
   reproducción ni como refutación.

## Lo que haría falta de ellos para cerrar lo que quede abierto

La secuencia de los dos extremos de 10 nt, y si la horquilla se buscó en una sola
hebra o en las dos. Se anotará en el veredicto si alguna de las dos cosas basta
para explicar una diferencia.
