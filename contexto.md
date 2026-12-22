# contexto.md — Replicador

- **Qué es:** re-comprobación independiente de las afirmaciones computacionales de
  [Claude Conjectures](https://conjectures.claude.com/) (Anthropic, 17 dic 2026), con datos
  públicos, sin laboratorio y sin presupuesto.
- **Por qué:** las 270 conjeturas no están revisadas por pares y Anthropic reconoce que sus
  búsquedas fueron sin ciego. Las becas de prueba experimental son solo para academia y
  organizaciones sin fines de lucro, pero la parte computacional la puede rehacer cualquiera.
- **Alcance, y no se cruza:** solo análisis computacional de datos públicos y evaluación de
  modelos. Nada de laboratorio húmedo, diseño de agentes patógenos, toxinas ni síntesis de
  genomas.
- **Cómputo:** CPU; cada script corre en segundos. Los genomas se bajan por accesión de la
  API de NCBI Datasets y no se versionan (ver .gitignore).
- **Estado (22 dic 2026):** triaje de las 270 hecho; conjetura 153 reproducida; conjetura
  177 parcial. Siguiente: elegir el resto del lote de 10 a 20 y pre-registrarlas.
- **Fuente del catálogo:** se lee de un espejo público no oficial en GitHub
  (adit-chandra/claude-conjectures) que publica `data/index.json` y una página JSON por
  conjetura. La fuente autoritativa sigue siendo el sitio de Anthropic.
