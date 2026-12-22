# Pre-registro — conjetura 153

**Afirmación a comprobar:** en *Psammoneis japonica* (GCA_008632985.1), el 36% de las
ventanas de 2 kb tienen menos del 15% del TA esperado por composición de bases, contra un
máximo de 0.4% en otros ensamblados de diatomeas.

**Método que voy a implementar desde la descripción, sin ver código ajeno:** ventanas no
solapadas de 2 kb; esperado = nT·nA/(L−1); ventana cicatrizada si TA observado < 0.15 ×
esperado; se descartan ventanas con más del 10% de bases ambiguas y aquellas con menos de
5 TA esperados.

**Criterio de reproducción, fijado antes de correr:**
- Se reproduce si el porcentaje de ventanas cicatrizadas en el genoma focal cae dentro de
  ±3 puntos porcentuales de 36%.
- Los controles citados deben quedar por debajo de su techo publicado (0.4%).
- Además agrego dos diatomeas que el catálogo no cita. Si alguna de ellas sale por encima
  del 5%, el contraste depende de la selección de genomas y el veredicto baja a parcial.

**Qué NO comprueba este paso:** la causa (mutación contra sesgo composicional antiguo).
