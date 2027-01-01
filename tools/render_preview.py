"""Gera uma imagem de uma aba para revisão: python tools/render_preview.py saida.png [aba] [parada]"""

from __future__ import annotations

import os
import sys
import time

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication  # noqa: E402

from platina_re5.__main__ import tema  # noqa: E402
from platina_re5.page import GuidePage  # noqa: E402


def main() -> int:
    saida = sys.argv[1]
    app = QApplication([])
    app.setStyleSheet(tema())
    pagina = GuidePage()
    pagina.resize(1100, 860)
    pagina.show()
    pagina.abrir_aba(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    if len(sys.argv) > 3:
        pagina.ir_para(sys.argv[3])
    fim = time.time() + 5  # tempo para as fotos chegarem
    while time.time() < fim:
        app.processEvents()
        time.sleep(0.01)
    pagina.grab().save(saida)
    pagina.encerrar()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
