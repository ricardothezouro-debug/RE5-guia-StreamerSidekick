"""Nenhum teste toca a pasta real do Sidekick, nem sem isolar o ambiente na linha de comando."""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

FONTE = Path(__file__).resolve().parents[1] / "src"
if str(FONTE) not in sys.path:
    sys.path.insert(0, str(FONTE))

_ISOLADO = tempfile.mkdtemp(prefix="re5-guia-testes-")
for _nome in ("HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "XDG_CONFIG_HOME"):
    os.environ[_nome] = _ISOLADO
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
