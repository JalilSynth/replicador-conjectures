# Conjetura 153 — re-conteo independiente (22 dic 2026)

**Conjetura:** "La hipermutación de ADN no transcrito pudo haber agotado los dinucleótidos
TA en dos quintas partes del genoma de una diatomea" (*Psammoneis japonica*).

**Criterio con el que lo juzgo (escrito DESPUÉS de correr el análisis, no es un
pre-registro):** reproducir el conteo usando solo el
criterio publicado (ventanas de 2 kb, "cicatrizada" = TA observado por debajo del 15% del
TA esperado por composición de bases, esperado = nT·nA/(L−1)), bajando los ensamblados
públicos por accesión y sin mirar las cifras del catálogo durante la implementación. Se
considera reproducido si el porcentaje de ventanas cicatrizadas cae dentro de ±3 puntos
de lo publicado y si los controles quedan por debajo de su techo publicado.

Lo que sí puedo sostener con prueba, y es más débil que un pre-registro: el script no
contiene ninguna de las cifras publicadas, así que el conteo no se ajustó para llegar a
ellas; y los dos genomas de control que agregué se eligieron antes de conocer su
resultado, aunque después de ver el del genoma focal.

**Código:** `scar.py` (sin dependencias; 2 s por genoma en CPU).

| Genoma | Accesión | Publicado | Mi re-conteo | ¿Coincide? |
|---|---|---|---|---|
| *Psammoneis japonica* | GCA_008632985.1 | 36% de ventanas | **35.65%** (15,983 / 44,828) | sí |
| *Asterionellopsis* sp. RCC1712 | GCA_977969985.1 | 13–17% | **14.09%** | sí |
| *Asterionellopsis glacialis* (sin cicatriz) | GCA_014885115.2 | control, ≤0.4% | **0.06%** | sí |
| *Gomphonema* sp. RCC431 | GCA_988277055.1 | "también muestra la cicatriz" | **13.32%** | sí |
| *Phaeodactylum tricornutum* (control mío, no citado) | GCF_000150955.2 | — | **0.00%** | — |
| *Thalassiosira pseudonana* (control mío, no citado) | GCF_000149405.2 | — | **0.00%** | — |

El tamaño del ensamblado también cuadra: 91,430,650 bp contra los 91.4 Mb publicados.

**Veredicto de este paso:** el conteo se reproduce. Los dos controles que agregué por mi
cuenta, que el catálogo no cita, también salen en 0.00%, así que el contraste no es un
artefacto de haber elegido los genomas de comparación.

**Lo que esto NO prueba todavía:** que la causa sea mutación y no sesgo composicional
antiguo. Esa parte de la evidencia (86% de sitios TA cambiados a TG/CA en copias de un
mismo repetido, codones de tirosina conservados dentro y fuera de la cicatriz) necesita
alineamiento de copias repetidas y de genes homólogos de grupos externos, y es el
siguiente paso. Los propios autores anotan como limitación que podría ser reparación
sesgada en cromatina no transcrita en vez de un mutador dedicado.
