# Criterio de juicio — conjetura 177 (post hoc)

> **Aviso: este criterio se escribió DESPUÉS de correr el análisis (post hoc).**
> No es un pre-registro. Se deja escrito para que quede claro con qué regla se
> juzgó el resultado, pero la regla pudo haberse acomodado a lo que ya se había
> visto. Solo las conjeturas con un commit de criterio anterior al del análisis
> cuentan como pre-registradas.

**Afirmación a comprobar:** en el genoma borrador de *Spyradenecus* sp045613865
(GCA_045613865.1), el sesgo GC medido en posiciones de codón cuádruplemente degeneradas
escalona hacia arriba más de 0.3 en el 51% de 45 sitios de arreglos de repetidos de 22 pb,
contra 25–33% en regiones control, con una media de +0.345 (variante que usa solo genes
con coincidencia en Pfam-A) y +0.47 en los arreglos largos.

**Método que implemento:** detección de arreglos como unidades TCAAA-N9-TTTGA que empiezan
cada 21–23 pb, con un desajuste permitido, unidades a menos de 1.5 kb fusionadas en un
sitio; el arreglo se enmascara junto con 1 kb a cada lado; el escalón es la diferencia de
sesgo GC entre los 8 kb posteriores y los 8 kb anteriores. Genes predichos con Prodigal
(pyrodigal) porque no hay anotación publicada del borrador; posiciones cuádruplemente
degeneradas tomadas de las ocho familias de codones correspondientes.

**Criterio de reproducción (escrito después de correr):**
- Se reproduce si la fracción de sitios con escalón mayor a 0.3 queda dentro de ±10 puntos
  de 51% y la media dentro de ±0.1 de la publicada.
- Los arreglos largos deben dar un escalón mayor que los cortos.
- Los controles deben quedar claramente por debajo de los arreglos.

**Limitación que los propios autores anotan:** el escalón también
aparece junto a extremos de cóntigo sin repetidos, así que mido eso también.
