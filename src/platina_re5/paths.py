"""Onde o guia guarda progresso e fotos, na convenção de cada sistema."""

from __future__ import annotations

import os
import ssl
import sys
import urllib.request
from functools import lru_cache
from pathlib import Path
from typing import Any

from . import guide_data

APP_NAME = "StreamerSidekick"


def _raiz_reserva() -> Path:
    """A mesma regra do Sidekick, para quando o guia roda sozinho."""
    if sys.platform == "win32":
        base = os.getenv("APPDATA") or os.getenv("LOCALAPPDATA")
        if base:
            return Path(base) / APP_NAME
        return Path.home() / ".streamer_sidekick"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / APP_NAME
    xdg = os.getenv("XDG_CONFIG_HOME")
    return (Path(xdg) if xdg else Path.home() / ".config") / APP_NAME


def _raiz_platinas() -> Path:
    try:
        from streamer_sidekick.core.paths import user_data_dir  # type: ignore

        return Path(user_data_dir("platinas"))
    except ImportError:
        return _raiz_reserva() / "platinas"


def guide_dir() -> Path:
    """Pasta deste guia. Fica fora do plugin e sobrevive a atualizações."""
    pasta = _raiz_platinas() / guide_data.GUIDE_ID
    pasta.mkdir(parents=True, exist_ok=True)
    return pasta


def guide_dir_label() -> str:
    return str(guide_dir())


@lru_cache(maxsize=1)
def _contexto_tls() -> ssl.SSLContext:
    """O Python do macOS pode vir sem certificados. Nesse caso usa o certifi."""
    contexto = ssl.create_default_context()
    if contexto.cert_store_stats().get("x509_ca", 0) > 0:
        return contexto
    try:
        import certifi  # type: ignore

        contexto.load_verify_locations(cafile=certifi.where())
    except (ImportError, OSError):
        pass
    return contexto


def urlopen(pedido: Any, timeout: float) -> Any:
    try:
        from streamer_sidekick.core.net import urlopen as do_sidekick  # type: ignore
    except ImportError:
        return urllib.request.urlopen(pedido, timeout=timeout, context=_contexto_tls())
    return do_sidekick(pedido, timeout=timeout)
