# Enmienda al criterio de la conjetura 176 — antes de correr el análisis enmendado

> **Escrita y subida ANTES de correr el análisis nuevo.** El análisis con el criterio
> original ya se corrió y su resultado está más abajo, porque es el motivo de la enmienda;
> el análisis que esta enmienda describe todavía no se ha ejecutado.

## Qué pasó con el criterio original

El criterio identificaba el dominio β con PF20586 (DUF6788). Resultado del censo sobre los
834 genomas de referencia de arqueas: **cero genes Fic con ese dominio**, así que el
veredicto, por la regla de "menos de 30 genes" que yo mismo fijé, sería *no concluyente*.
Comprobé además directamente que PF20586 no da ni un solo acierto en 8 de esos genomas, de
modo que el cero no viene de la co-ocurrencia sino del detector.

Releyendo el catálogo con cuidado, la razón está en su propio texto: dice que, **entre las
familias de Pfam, el dominio "coincidió solamente con DUF6788 y el extremo N de las
transposasas IS1634"**. O sea que DUF6788 es su pariente más cercano en Pfam, no el dominio.
Ellos lo detectaron con 150 secuencias propias del dominio, que no publicaron como perfil.
Mi identificación fue una suposición razonable y resultó equivocada.

## Qué cambio

El catálogo sí publica un representante: el modelo de AlphaFold **A0A849QMJ7**. Esa entrada
de UniProt está **borrada** ("Not part of a reference proteome"), pero la recuperé del
archivo UniParc: **UPI0019F53AFF**, 57 residuos.

- **Detección del dominio:** búsqueda por secuencia con phmmer, usando esa secuencia de 57
  residuos como consulta, con valor E ≤ 1e-5, en lugar del perfil PF20586.
- **Todo lo demás queda igual:** la muestra, Prodigal, PF02661 para Fic, la ventana de 200 pb
  con 100 y 300 como sensibilidad, los controles y los umbrales de veredicto.

**Por qué esto no es acomodar el resultado:** una sola secuencia de 57 residuos es un
detector más débil que un perfil hecho con 150, así que es de esperar que encuentre **menos**
dominios que ellos. Encontrar menos encoge el grupo "con dominio" y empuja el veredicto
hacia *no concluyente*, no hacia confirmar la conjetura. El sesgo va en mi contra, y lo dejo
escrito antes de ver los números.

## Resultado incidental que ya puedo reportar del análisis original

Con el detector viejo, todos los genes Fic encontrados cayeron en el grupo "sin dominio", y
ahí las cajas pareadas aparecen en el **8.7%** de 860 genes Fic contra el **3.3%** de 8,308
genes al azar en ventana de 100 pb: 2.6 veces más. El catálogo anota exactamente eso como
limitación propia, que "los genes Fic de arqueas sin el dominio las tenían tres veces más
seguido que genes al azar". Esa sub-afirmación se reproduce sin depender de la enmienda.
