# Estado de la réplica a escala de c178 — en pausa

**La réplica a escala NO se ha corrido.** El criterio está pre-registrado en
[CRITERIO_ESCALA.md](CRITERIO_ESCALA.md), en un commit anterior a este, y el código
(`escala.py`) ya está probado y listo, pero la corrida sobre la muestra de 300 genomas
quedó pausada el 22 dic 2026 a petición de Amo. Aquí no hay ningún veredicto.

**Lo que sí está verificado, y es solo una prueba de humo de dos genomas, no un resultado:**

- El buscador de dominio encuentra 1 gen RhuM en *Salmonella* Typhimurium LT2
  (GCF_000006945.2), que es lo esperado porque RhuM se nombró en la isla SPI-3 de esa
  bacteria. Ese gen no contiene un palíndromo perfecto con brazos de 13 pb.
- En los 4,628 genes restantes de ese genoma hay 1 con un palíndromo así, y en los 2,009
  genes de *Campylobacter jejuni* (GCF_000006985.1), ninguno.
- Cada genoma toma unos 4.5 segundos, así que la muestra de 300 son unos 25 minutos.

Con dos genomas no se puede decir nada sobre la frecuencia publicada del 82%: ese gen puede
ser perfectamente uno del 18% restante. **Un dato no es una frecuencia**, igual que un
ejemplo confirmado no confirmaba una frecuencia en el otro sentido.

**Para retomar:**

```bash
pip install pyrodigal pyhmmer
curl -L -o PF13310.hmm.gz 'https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF13310/?annotation=hmm' && gunzip PF13310.hmm.gz
# lista de accesiones: API de NCBI Datasets, reference_only=true, bacteria y arqueas
python3 escala.py accessions_all.txt PF13310.hmm salida.jsonl 300
```

El script escribe una línea JSON por genoma y se puede detener y continuar sin perder lo
hecho.

**Una diferencia de método que habrá que mirar al retomar:** mi definición de palíndromo
perfecto (brazos de 13 pb, complemento inverso exacto) sale del ejemplo que el propio
catálogo cita, pero es posible que la mayoría de los palíndromos publicados lleven algún
desapareamiento. Si la versión estricta no da la frecuencia, hay que correr también una
versión que permita un desapareamiento, reportando cuál es la principal y cuál la
secundaria, no quedarse con la que salga mejor.
