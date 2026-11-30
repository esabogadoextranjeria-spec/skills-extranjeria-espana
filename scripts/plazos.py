#!/usr/bin/env python3
"""Cálculo de plazos administrativos (art. 30 Ley 39/2015).

Uso:
    python plazos.py meses 2026-11-14 1
    python plazos.py habiles 2026-11-14 10 --festivos festivos.txt
    python plazos.py meses 2026-06-20 2 --contencioso

- «meses»: art. 30.4. Se cuenta desde el día siguiente a la notificación y el
  plazo concluye el mismo día del mes de vencimiento en que se notificó. Si en
  ese mes no hay día equivalente, concluye el último día del mes. Si el último
  día es inhábil, se prorroga al primer día hábil siguiente (art. 30.5).
- «habiles»: art. 30.2. Se excluyen sábados, domingos y festivos.

- «--contencioso»: para el recurso contencioso-administrativo. Durante agosto no
  corre el plazo para interponerlo (art. 128.2 LJCA): si el plazo atraviesa
  agosto, el vencimiento se desplaza un mes. Con notificación en agosto el
  inicio del cómputo es discutido y el script no lo calcula.

Los festivos se pasan en un fichero de texto, una fecha AAAA-MM-DD por línea
(las líneas que empiezan por # se ignoran). El usuario debe incluir los
festivos nacionales, autonómicos y locales que correspondan (art. 30.6 y 30.7).

Herramienta orientativa: no sustituye la revisión de un profesional.
"""
from __future__ import annotations

import argparse
import calendar
from datetime import date, timedelta


def es_habil(d: date, festivos: set[date]) -> bool:
    return d.weekday() < 5 and d not in festivos


def siguiente_habil(d: date, festivos: set[date]) -> date:
    while not es_habil(d, festivos):
        d += timedelta(days=1)
    return d


def plazo_meses(notificacion: date, meses: int, festivos: set[date] | None = None) -> date:
    festivos = festivos or set()
    total = notificacion.month - 1 + meses
    anio, mes = notificacion.year + total // 12, total % 12 + 1
    dia = min(notificacion.day, calendar.monthrange(anio, mes)[1])
    return siguiente_habil(date(anio, mes, dia), festivos)


def _sumar_meses(d: date, meses: int) -> date:
    total = d.month - 1 + meses
    anio, mes = d.year + total // 12, total % 12 + 1
    return date(anio, mes, min(d.day, calendar.monthrange(anio, mes)[1]))


def plazo_meses_contencioso(notificacion: date, meses: int, festivos: set[date] | None = None) -> date:
    """Plazo por meses sin computar agosto (art. 128.2 LJCA).

    Si dentro del plazo cae algún día de agosto, el vencimiento se desplaza un
    mes: lo que quedaba por correr en agosto corre en septiembre.
    Con notificación en agosto el inicio del cómputo es discutido: se rechaza.
    """
    if notificacion.month == 8:
        raise ValueError("Notificación en agosto: el inicio del cómputo es discutido; calcúlalo a mano.")
    festivos = festivos or set()
    fin = _sumar_meses(notificacion, meses)
    d = notificacion + timedelta(days=1)
    while d <= fin:
        if d.month == 8:
            fin = _sumar_meses(_sumar_meses(notificacion, meses), 1)
            break
        d += timedelta(days=1)
    return siguiente_habil(fin, festivos)


def plazo_habiles(notificacion: date, dias: int, festivos: set[date] | None = None) -> date:
    festivos = festivos or set()
    d, contados = notificacion, 0
    while contados < dias:
        d += timedelta(days=1)
        if es_habil(d, festivos):
            contados += 1
    return d


def leer_festivos(ruta: str | None) -> set[date]:
    if not ruta:
        return set()
    with open(ruta, encoding="utf-8") as f:
        return {
            date.fromisoformat(linea.strip())
            for linea in f
            if linea.strip() and not linea.lstrip().startswith("#")
        }


def main() -> None:
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("tipo", choices=["meses", "habiles"])
    p.add_argument("notificacion", type=date.fromisoformat, help="Fecha de notificación AAAA-MM-DD")
    p.add_argument("cantidad", type=int)
    p.add_argument("--festivos", help="Fichero con festivos, uno por línea")
    p.add_argument("--contencioso", action="store_true", help="No computa agosto (art. 128.2 LJCA)")
    a = p.parse_args()
    fest = leer_festivos(a.festivos)
    if a.tipo == "meses":
        fn = plazo_meses_contencioso if a.contencioso else plazo_meses
    else:
        fn = plazo_habiles
    try:
        fin = fn(a.notificacion, a.cantidad, fest)
    except ValueError as e:
        p.exit(1, f"{e}\n")
    print(f"Último día del plazo: {fin.isoformat()} ({['lunes','martes','miércoles','jueves','viernes','sábado','domingo'][fin.weekday()]})")


if __name__ == "__main__":
    main()
