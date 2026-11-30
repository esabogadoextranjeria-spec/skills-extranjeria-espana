# Extranjería España: skills de Claude

[![tests](https://github.com/esabogadoextranjeria-spec/skills-extranjeria-espana/actions/workflows/tests.yml/badge.svg)](https://github.com/esabogadoextranjeria-spec/skills-extranjeria-espana/actions/workflows/tests.yml)
![Licencia MIT](https://img.shields.io/badge/licencia-MIT-blue)
![Normativa](https://img.shields.io/badge/normativa-RD%201155%2F2024-orange)

Skills abiertas para que Claude responda con rigor sobre **derecho de extranjería en España**, con la normativa
vigente: el **RD 1155/2024** (Reglamento de Extranjería en vigor desde el 20/05/2025), la LO 4/2000, la Ley 14/2013,
la Ley 39/2015, el Código Civil y la Orden JUS/1625/2016. **Cada dato cita su artículo.**

*English summary below.*

## El problema

Los modelos de IA siguen respondiendo con el reglamento **derogado** (RD 557/2011). Errores típicos que estas skills corrigen:

| Lo que dice la IA | Lo vigente | Fuente |
|---|---|---|
| Renovar «60 días antes o 90 después» | 2 meses antes / 3 meses después | arts. 64.1, 71.1, 80.1 RD 1155/2024 |
| El arraigo familiar es para padres de menores españoles | Ahora es la residencia de familiar de español | arts. 94 y 127.e RD 1155/2024 |
| Se puede pedir la nacionalidad con el DELE «en trámite» | Hay que tenerlo aprobado al presentar | art. 10.1 Orden JUS/1625/2016; SAN de 8/4/2026 |
| El segundo intento del CCSE tiene 18 meses | 6 meses desde el primer examen | Instituto Cervantes |
| Los reagrupados pueden trabajar sin trámite | Los ascendientes no | arts. 65.2 y 69.6 RD 1155/2024 |
| Renovar con «18 meses cotizados en 24» | 9 meses de alta en 12 | art. 80.2 RD 1155/2024 |

## Qué incluye

| Skill | Para qué |
|---|---|
| [`plazos-extranjeria`](skills/plazos-extranjeria/SKILL.md) | Requerimientos, recursos, renovaciones, TIE, jura |
| [`arraigos`](skills/arraigos/SKILL.md) | Las cinco modalidades del RD 1155/2024 y qué pasa después |
| [`reagrupacion-familiar`](skills/reagrupacion-familiar/SKILL.md) | Requisitos, medios, plazos y trabajo de los reagrupados |
| [`familiar-de-espanol`](skills/familiar-de-espanol/SKILL.md) | Residencia de familiares de españoles (arts. 93-99) |
| [`estudios`](skills/estudios/SKILL.md) | Estancia por estudios: tres vías, plazos y después |
| [`nomada-digital`](skills/nomada-digital/SKILL.md) | Teletrabajo internacional (Ley 14/2013) |
| [`larga-duracion`](skills/larga-duracion/SKILL.md) | Larga duración nacional y UE |
| [`nacionalidad-residencia`](skills/nacionalidad-residencia/SKILL.md) | Años, DELE/CCSE, tramitación, recursos y jura |

Y un **calculador de plazos** probado ([`scripts/plazos.py`](scripts/plazos.py)), según el art. 30 de la Ley 39/2015:

```bash
python scripts/plazos.py meses 2026-11-14 1                        # recurso de reposición
python scripts/plazos.py habiles 2026-11-14 10 --festivos f.txt    # requerimiento
python scripts/plazos.py meses 2026-07-15 2 --contencioso          # contencioso: agosto no computa
```

## Instalación

**Claude Code** (como plugin):

```
/plugin marketplace add esabogadoextranjeria-spec/skills-extranjeria-espana
/plugin install extranjeria-espana@extranjeria-espana
```

**Claude Code** (a mano): copia cada carpeta de `skills/` en `~/.claude/skills/`.

**Claude.ai**: Ajustes → Capacidades → Skills → sube la carpeta de la skill comprimida en .zip.

## Casos de prueba

[`evals/casos.md`](evals/casos.md) recoge preguntas reales con la respuesta correcta y el artículo, para comprobar
que un modelo con las skills responde bien.

## Revisión jurídica

Contenido revisado por **Yoel Alejandro Hernández García**, abogado colegiado en el ICAM (30/11/2026).

## Cómo se mantiene

- Cada dato se contrasta con el **texto consolidado del BOE** antes de publicarse.
- La STS de 8/7/2026 (BOE-A-2026-19632) anuló varios incisos del RD 1155/2024: las skills ya lo tienen en cuenta.
- Cambios en [CHANGELOG.md](CHANGELOG.md). Para avisar de un dato desfasado, abre un
  [issue](../../issues/new/choose) con el enlace al BOE. Ver [CONTRIBUTING.md](CONTRIBUTING.md).

## Aviso

Información general, no asesoramiento jurídico. Cada caso necesita la revisión de un profesional colegiado.

## Licencia

Código bajo [MIT](LICENSE). Textos de las skills bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).

---

## English summary

Open Claude skills for **Spanish immigration law**, updated to Royal Decree 1155/2024 (in force since May 2025).
General-purpose models still answer with the repealed 2011 regulation; these skills fix the most common errors and
cite the article in the official gazette (BOE) for every rule. Eight skills cover deadlines, family-ties residence
(arraigo), family reunification, family members of Spanish citizens, students, digital nomads, long-term residence
and citizenship. Includes a tested deadline calculator implementing Article 30 of Law 39/2015 and the August rule for
court appeals. Content reviewed by Yoel Alejandro Hernández García, lawyer, Madrid Bar Association (ICAM).
Install in Claude Code with `/plugin marketplace add esabogadoextranjeria-spec/skills-extranjeria-espana`.
