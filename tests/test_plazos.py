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


from plazos import plazo_meses_contencioso  # noqa: E402


def test_contencioso_sin_agosto_igual_que_meses():
    assert plazo_meses_contencioso(date(2025, 10, 14), 2) == date(2025, 12, 15)  # 14/12/2025 domingo -> lunes


def test_contencioso_atraviesa_agosto():
    # Notificado 20/06/2025: 2 meses = 20/08/2025, dentro de agosto
    # -> 20/09/2025 (sábado) -> lunes 22/09/2025
    assert plazo_meses_contencioso(date(2025, 6, 20), 2) == date(2025, 9, 22)


def test_contencioso_agosto_entero():
    # Notificado 15/07/2025: 2 meses = 15/09/2025; agosto no corre -> 15/10/2025 (miércoles)
    assert plazo_meses_contencioso(date(2025, 7, 15), 2) == date(2025, 10, 15)


def test_contencioso_notificado_en_agosto_se_rechaza():
    import pytest
    with pytest.raises(ValueError):
        plazo_meses_contencioso(date(2025, 8, 10), 2)
