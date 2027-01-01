"""Rodar sozinho: PYTHONPATH=src python -m platina_re5"""

from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication

from .cores import cor
from .guide_data import GAME_NAME


def tema() -> str:
    """Estilo parecido com o do Sidekick, só para quando o guia roda fora dele."""
    return f"""
QWidget{{background:{cor('canvas')};color:{cor('ink')};font-size:14px}}
QLabel,QCheckBox{{background:transparent}}
QLabel#PageTitle{{font-size:28px;font-weight:700}}
QLabel#SectionTitle{{font-size:18px;font-weight:600}}
QLabel#CardTitle{{font-size:16px;font-weight:600}}
QLabel#Muted{{color:{cor('ink-muted')}}}
QLabel#Caption{{color:{cor('ink-faint')};font-size:12px}}
QLabel#StatusPill,QPushButton#StatusPill{{border:1px solid {cor('hairline-strong')};padding:4px 8px;color:{cor('ink-muted')}}}
.QFrame#NeonPanel{{background:{cor('surface')};border:1px solid {cor('hairline')};border-radius:4px}}
QLineEdit,QComboBox{{background:{cor('sunken')};border:1px solid {cor('control-border')};padding:7px 10px}}
QPushButton{{background:{cor('surface-raised')};border:1px solid {cor('hairline-strong')};padding:7px 12px}}
QPushButton:hover{{border-color:{cor('primary')}}}
QPushButton#PrimaryButton{{background:{cor('primary')};color:{cor('on-primary')};font-weight:600}}
QCheckBox::indicator{{width:18px;height:18px;border:1px solid {cor('control-border')};background:{cor('sunken')}}}
QCheckBox::indicator:checked{{border-color:{cor('primary')};background:{cor('primary')}}}
QScrollArea{{border:0}}
"""


def main() -> int:
    from .page import GuidePage

    app = QApplication(sys.argv)
    app.setStyleSheet(tema())
    pagina = GuidePage()
    pagina.setWindowTitle(GAME_NAME)
    pagina.resize(1100, 860)
    pagina.show()
    app.aboutToQuit.connect(pagina.encerrar)
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
