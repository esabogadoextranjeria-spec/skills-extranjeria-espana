# Skills de extranjería española para Claude

Skills abiertas para que Claude (Claude Code, Claude.ai y otros agentes compatibles) responda con rigor sobre
**derecho de extranjería en España**, con la normativa vigente: **RD 1155/2024** (nuevo Reglamento de Extranjería,
en vigor desde el 20/05/2025), LO 4/2000, Ley 39/2015, Código Civil y Orden JUS/1625/2016.

Los modelos de IA suelen responder con el reglamento derogado (RD 557/2011): plazos de «60/90 días naturales»,
arraigo familiar para padres de menores españoles, «18 meses» para el segundo intento del CCSE… Estas skills
corrigen eso y citan el artículo de cada dato.

Pensadas para abogados, gestorías, ONG y servicios de orientación a personas migrantes.

## Qué incluye

| Skill | Para qué |
|---|---|
| [`plazos-extranjeria`](skills/plazos-extranjeria/SKILL.md) | Requerimientos, recursos, renovaciones, TIE, jura |
| [`arraigos`](skills/arraigos/SKILL.md) | Las cinco modalidades del RD 1155/2024 y qué pasa después |
| [`reagrupacion-familiar`](skills/reagrupacion-familiar/SKILL.md) | Requisitos, medios, plazos y trabajo de los reagrupados |
| [`nacionalidad-residencia`](skills/nacionalidad-residencia/SKILL.md) | Años, DELE/CCSE, tramitación, recursos y jura |

Y un calculador de plazos según el art. 30 de la Ley 39/2015:

```bash
python scripts/plazos.py meses 2026-11-14 1          # recurso de reposición
python scripts/plazos.py habiles 2026-11-14 10 --festivos festivos.txt   # requerimiento
```

## Instalación

**Claude Code**: copia la carpeta de cada skill en `~/.claude/skills/` (o en `.claude/skills/` de tu proyecto).

**Claude.ai**: Ajustes → Capacidades → Skills → sube la carpeta de la skill comprimida en .zip.

## Pruebas

```bash
python -m pytest tests
```

## Fuentes y actualización

Cada dato está contrastado con el texto consolidado del BOE (fecha de la última revisión: noviembre de 2026).
La normativa de extranjería cambia a menudo: si ves un dato desfasado, abre un *issue* con el enlace al BOE.

## Aviso

Información general, no asesoramiento jurídico. Cada caso necesita la revisión de un profesional.

## Licencia

Código bajo [MIT](LICENSE). Textos de las skills bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).
