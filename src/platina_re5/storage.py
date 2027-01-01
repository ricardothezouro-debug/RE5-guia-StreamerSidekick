"""Progresso e preferências em disco, fora da pasta do plugin."""

from __future__ import annotations

import json
import logging
import os
from pathlib import Path

from .paths import guide_dir

log = logging.getLogger(__name__)


def _ler(nome: str):
    try:
        return json.loads((guide_dir() / nome).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except (OSError, ValueError) as erro:
        log.warning("Não consegui ler %s: %s", nome, erro)
        return None


def _gravar(nome: str, dados) -> bool:
    """Grava em arquivo temporário e troca, para uma queda não deixar meio arquivo."""
    try:
        destino: Path = guide_dir() / nome
        temporario = destino.with_suffix(".tmp")
        temporario.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
        os.replace(temporario, destino)
        return True
    except OSError as erro:
        log.warning("Não consegui salvar %s: %s", nome, erro)
        return False


def load_progress() -> set[str]:
    dados = _ler("progress.json")
    return {x for x in dados if isinstance(x, str)} if isinstance(dados, list) else set()


def save_progress(feitos: set[str]) -> bool:
    return _gravar("progress.json", sorted(feitos))


def load_ui() -> dict:
    dados = _ler("ui.json")
    return dados if isinstance(dados, dict) else {}


def save_ui(prefs: dict) -> bool:
    return _gravar("ui.json", prefs)
