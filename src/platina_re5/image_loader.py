"""Fotos por endereço, com cópia em disco e aviso quando não carregam."""

from __future__ import annotations

import hashlib
import logging
import os
from pathlib import Path
from typing import Callable
from urllib import request

from PySide6.QtCore import QObject, QThread, Signal
from PySide6.QtGui import QImage

from .paths import guide_dir, urlopen

log = logging.getLogger(__name__)
MAX_PARALELO = 6
AGENTE = "StreamerSidekick-Guide/1.0"


def caminho_local(url: str) -> Path:
    pasta = guide_dir() / "img_cache"
    pasta.mkdir(parents=True, exist_ok=True)
    final = Path(url.split("?")[0]).suffix.lower() or ".img"
    return pasta / (hashlib.sha1(url.encode("utf-8")).hexdigest() + final)


class _Baixador(QThread):
    pronto = Signal(str, str)  # endereço, erro (vazio quando deu certo)

    def __init__(self, url: str, destino: Path) -> None:
        super().__init__()
        self.url = url
        self._destino = destino

    def run(self) -> None:
        try:
            pedido = request.Request(self.url, headers={"User-Agent": AGENTE})
            with urlopen(pedido, timeout=20) as resposta:
                dados = resposta.read()
            if QImage.fromData(dados).isNull():
                raise ValueError("a resposta não é uma imagem")
            temporario = self._destino.with_suffix(".part")
            temporario.write_bytes(dados)
            os.replace(temporario, self._destino)
            self.pronto.emit(self.url, "")
        except Exception as erro:  # rede, disco ou resposta estranha: a tela avisa
            self.pronto.emit(self.url, str(erro) or type(erro).__name__)


class ImageLoader(QObject):
    """carregar(url, ok, falha): ok recebe o caminho em disco, falha recebe o motivo."""

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._ativos: dict[str, _Baixador] = {}
        self._fila: list[str] = []
        self._esperando: dict[str, list[tuple[Callable, Callable]]] = {}

    def carregar(self, url: str, ok: Callable[[Path], None], falha: Callable[[str], None]) -> None:
        local = caminho_local(url)
        if local.exists():
            ok(local)
            return
        self._esperando.setdefault(url, []).append((ok, falha))
        if url not in self._ativos and url not in self._fila:
            self._fila.append(url)
        self._andar()

    def esquecer(self, fotos) -> None:
        """Não avisa mais fotos que saíram da tela. O download em curso termina e fica em disco."""
        donas = set(fotos)
        for url in list(self._esperando):
            vivos = [par for par in self._esperando[url] if getattr(par[0], "__self__", None) not in donas]
            if vivos:
                self._esperando[url] = vivos
                continue
            del self._esperando[url]
            if url in self._fila:
                self._fila.remove(url)

    def _andar(self) -> None:
        while self._fila and len(self._ativos) < MAX_PARALELO:
            url = self._fila.pop(0)
            baixador = _Baixador(url, caminho_local(url))
            baixador.pronto.connect(self._chegou)
            self._ativos[url] = baixador
            baixador.start()

    def _chegou(self, url: str, erro: str) -> None:
        baixador = self._ativos.pop(url, None)
        if baixador is not None:
            baixador.wait()
            baixador.deleteLater()
        if erro:
            log.warning("Foto não carregou (%s): %s", url, erro)
        for ok, falha in self._esperando.pop(url, []):
            falha(erro) if erro else ok(caminho_local(url))
        self._andar()

    def encerrar(self) -> None:
        """Para tudo antes de a página sumir: um QThread vivo derruba o app."""
        self._fila.clear()
        self._esperando.clear()
        for baixador in list(self._ativos.values()):
            baixador.pronto.disconnect(self._chegou)
            if not baixador.wait(1500):
                baixador.terminate()
                baixador.wait(1000)
        self._ativos.clear()
