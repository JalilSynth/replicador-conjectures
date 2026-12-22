# Criterio de juicio — conjetura 178 (post hoc)

> **Aviso: este criterio se escribió DESPUÉS de correr el análisis (post hoc).**
> No es un pre-registro. Se deja escrito para que quede claro con qué regla se
> juzgó el resultado.

**Alcance de este paso:** la afirmación principal abarca 8,594 genomas y no cabe todavía en
este entorno. Lo que compruebo aquí es el ejemplo con nombre y coordenada: el gen RhuM del
cóntigo CAXXKE010000005.1 del ensamblado GCA_963674845.2 lleva un palíndromo perfecto de
27 pb en los codones 83 a 92.

**Método:** busco en todo el cóntigo los palíndromos perfectos de 26 pb o más (brazos que
son complemento inverso exacto, con cero o una base central sin aparear), sin usar perfiles
de dominio ni saber dónde está el gen RhuM, y después miro dónde caen respecto de los genes
predichos por Prodigal.

**Criterio (escrito después de correr):** se confirma el ejemplo si aparece un palíndromo
perfecto de unos 27 pb dentro de un gen y empieza en el codón 83 ± 1.

**Lo que sí se puede verificar leyendo el código, y es lo más fuerte que puedo sostener
aquí:** `palindromos.py` no menciona el codón 83, ni el gen RhuM, ni la longitud 27. La
búsqueda es ciega a la coordenada publicada: barre el cóntigo entero y ordena por longitud.

**Pendiente:** la réplica a escala (frecuencia por familia de dominio y control de barajado
de codones sinónimos) necesita perfiles de Pfam y un muestreo de genomas.
