# Conjetura 178 — comprobación del ejemplo (22 dic 2026)

**Conjetura:** "Miles de proteínas bacterianas y arqueanas pueden unirse a palíndromos de
ADN dentro de sus propias secuencias codificantes."

**Veredicto: el ejemplo con coordenada se confirma. La afirmación principal queda abierta.**

> El criterio se escribió después de correr el análisis: ver [CRITERIO.md](CRITERIO.md).
> Lo que sí se puede verificar leyendo `palindromos.py` es que la búsqueda no menciona el
> codón 83, ni el gen RhuM, ni la longitud 27.

## Lo que comprobé

El catálogo cita un ejemplo preciso: el gen RhuM del cóntigo CAXXKE010000005.1 del
ensamblado GCA_963674845.2 lleva un palíndromo perfecto de 27 pb en los codones 83 a 92.

Barrí el cóntigo entero buscando palíndromos perfectos de 26 pb o más, sin usar perfiles de
dominio. Aparecen cuatro. Tres caen fuera de todo gen predicho. El cuarto, de 27 pb, cae
dentro de un gen de 354 residuos en la hebra menos y **empieza en el codón 83**:

```
posición 206,317–206,343   CAGTTATCCGGAATTTCCGGATAACTG
brazos CAGTTATCCGGAA / TTCCGGATAACTG  (complemento inverso exacto)
base central T sin aparear
gen CAXXKE010000005.1_169, hebra −, 354 aa, codón 83
```

Como la longitud es impar, "palíndromo perfecto de 27 pb" solo puede querer decir dos
brazos de 13 pb que son complemento inverso exacto con una base central libre, que es
justo lo que hay. La coordenada publicada coincide, y la coincidencia vale porque el
barrido no sabía dónde buscar: fue el único palíndromo dentro de un gen en todo el cóntigo.

## Lo que falta

La afirmación principal —que el palíndromo aparece en el 71 al 86% de los genes RhuM,
ORF6N y YhcG en 8,594 genomas, contra 1 o 2% en doce familias control— no la toqué. Para
eso hace falta bajar un muestreo de genomas, identificar los dominios con perfiles de Pfam
y repetir el control de barajado de codones sinónimos, que es la pieza que de verdad
sostiene la conjetura: al barajar codones sinónimos la frecuencia publicada cae del 77-89%
al 2-9%, y ese contraste es lo que distingue un palíndromo seleccionado de un subproducto
de la secuencia de la proteína.

Un ejemplo confirmado no confirma una frecuencia. Lo registro como lo que es: un punto de
control que salió bien.

## Reproducir

```bash
pip install pyrodigal
python3 palindromos.py GCA_963674845.2.zip CAXXKE010000005.1
```
