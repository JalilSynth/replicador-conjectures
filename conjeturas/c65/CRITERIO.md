# Criterio de juicio — conjetura 65 (post hoc)

> **Aviso: este criterio se escribió DESPUÉS de correr el análisis (post hoc).**
> No es un pre-registro. Se deja escrito para que quede claro con qué regla se
> juzgó el resultado, pero la regla pudo haberse acomodado a lo que ya se había visto.

**Afirmaciones a comprobar** en el genoma GCA_022711115.1 (*Omnitrophales* no cultivada):

1. la proteína de 11,695 residuos lleva 33 copias exactas del motivo RSE[AVILMFWYC]R;
2. nueve proteínas ricas en el motivo acumulan 187 copias y el resto del proteoma solo 14;
3. en 1,000 barajadas de esa proteína el promedio de copias es 0.08.

**Método:** proteínas predichas con Prodigal (pyrodigal), coincidencias exactas del motivo
con expresión regular, y 1,000 barajadas de los residuos de la proteína más rica.

**Criterio de reproducción (escrito después de correr):** las tres cifras deben salir, con
tolerancia de ±2 copias en las dos primeras y el mismo orden de magnitud en el control de
barajado, que es estocástico.

**Lo que sí se puede verificar leyendo el código:** `rseor.py` no contiene ninguna de las
cifras publicadas ni el identificador de la proteína. Esa proteína se localiza ordenando el
proteoma por número de copias, no buscándola por nombre.
