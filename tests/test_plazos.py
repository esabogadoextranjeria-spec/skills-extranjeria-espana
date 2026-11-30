import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from plazos import plazo_habiles, plazo_meses  # noqa: E402


def test_mes_mismo_dia():
    # Notificado el martes 14/10/2025 -> vence el viernes 14/11/2025
    assert plazo_meses(date(2025, 10, 14), 1) == date(2025, 11, 14)


def test_mes_sin_dia_equivalente():
    # 31/01/2025 + 1 mes -> 28/02/2025 (viernes)
    assert plazo_meses(date(2025, 1, 31), 1) == date(2025, 2, 28)


def test_mes_cae_en_sabado_se_prorroga():
    # 15/10/2025 + 1 mes = sábado 15/11/2025 -> lunes 17/11/2025
    assert plazo_meses(date(2025, 10, 15), 1) == date(2025, 11, 17)


def test_dos_meses_cambio_de_anio():
    assert plazo_meses(date(2025, 11, 20), 2) == date(2026, 1, 20)


def test_habiles_salta_fin_de_semana():
    # Viernes 07/11/2025 + 10 hábiles -> viernes 21/11/2025
    assert plazo_habiles(date(2025, 11, 7), 10) == date(2025, 11, 21)


def test_habiles_con_festivo():
    fest = {date(2025, 12, 8)}
    # Viernes 05/12/2025 + 1 hábil, con el lunes 08/12 festivo -> martes 09/12
    assert plazo_habiles(date(2025, 12, 5), 1, fest) == date(2025, 12, 9)
