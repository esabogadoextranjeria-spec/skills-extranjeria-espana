# Cómo contribuir

Este repositorio solo admite datos **contrastados con la fuente primaria**.

## Avisar de un dato desfasado

Abre un *issue* con la plantilla «Dato desfasado» e incluye:

1. la skill y la línea;
2. lo que dice ahora y lo que debería decir;
3. el **enlace al BOE** (texto consolidado) o a la resolución judicial (ECLI o ROJ).

Sin fuente primaria no se cambia nada. Blogs, foros y grupos de Telegram no valen como fuente.

## Proponer un cambio

- Un cambio por *pull request*, con la fuente en la descripción.
- Cita el artículo junto a cada dato.
- Español claro: frases cortas, sin jerga innecesaria.
- No incluyas datos de clientes ni casos reales identificables.
- Si tocas `scripts/plazos.py`, añade una prueba en `tests/` y comprueba que `pytest` pasa.
