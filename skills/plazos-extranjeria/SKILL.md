---
name: plazos-extranjeria
description: Calcula y explica plazos de procedimientos de extranjería en España (requerimientos, recursos, renovaciones, TIE, contencioso). Úsala cuando se pregunte «¿hasta cuándo tengo?», «¿cuándo vence el plazo?», «¿cuándo renuevo?» o al revisar una notificación de Extranjería.
---

# Plazos de extranjería (España)

Antes de responder: pide la **fecha exacta de notificación** y el **tipo de acto**. Si la notificación es electrónica,
recuerda que se entiende rechazada a los **10 días naturales** sin acceso (art. 43.2 Ley 39/2015).

Para el cálculo usa `scripts/plazos.py` (art. 30 Ley 39/2015). Pide al usuario los festivos autonómicos y locales:
el script no los conoce. Para el recurso contencioso-administrativo añade `--contencioso`: agosto no computa
(art. 128.2 LJCA). Si la notificación es de agosto, calcula a mano y explica que el inicio del cómputo es discutido.

## Reglas de cómputo (Ley 39/2015)

- **Días**: se entienden hábiles; se excluyen sábados, domingos y festivos (art. 30.2).
- **Meses**: desde el día siguiente a la notificación; concluyen **el mismo día** del mes de vencimiento. Si no hay
  día equivalente, el último del mes (art. 30.4). Si el último día es inhábil, se prorroga al primer hábil (art. 30.5).

## Plazos frecuentes

| Trámite | Plazo | Base |
|---|---|---|
| Subsanar un requerimiento (general) | 10 días hábiles | art. 68.1 Ley 39/2015 |
| Ampliación del plazo de subsanación | hasta 5 días más, pedida antes de que venza | arts. 68.2 y 32.3 Ley 39/2015 |
| Requerimiento en arraigo | máximo 15 días | art. 130 RD 1155/2024 |
| Requerimiento en nacionalidad por residencia | 3 meses | art. 10.2 RD 1004/2015 |
| Recurso de reposición | 1 mes | art. 124.1 Ley 39/2015 |
| Recurso contencioso-administrativo | 2 meses (agosto no computa) | arts. 46.1 y 128.2 LJCA |
| Renovaciones (cuenta ajena, cuenta propia, reagrupación, arraigo familiar…) | 2 meses antes / 3 meses después de la caducidad | arts. 64.1, 71.1, 80.1, 86.1, 95.4 y 132.3 RD 1155/2024 |
| Solicitar la TIE | 1 mes desde la entrada o la concesión | art. 4.2 LOEX y art. 209 RD 1155/2024 |
| Jura o promesa tras conceder la nacionalidad | 180 días | art. 21.4 CC y art. 12.1 RD 1004/2015 |

## Avisos que debes dar

- No subsanar en plazo lleva a tener por **desistida** la solicitud y archivarla.
- Renovar después de la caducidad (dentro de los 3 meses) es posible pero es **infracción leve** (art. 52.b LOEX).
- Los «60 / 90 días naturales» de renovación eran del RD 557/2011, **derogado**: no los uses.
- Excepción: la residencia para buscar empleo tras los estudios (DA 17.ª Ley 14/2013) sí mantiene 60 días antes / 90 después.
- Cierra siempre con: «Información general; compruébalo con la notificación y con un profesional».
