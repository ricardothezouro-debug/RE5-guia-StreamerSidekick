"""Chaves de progresso. Uma coisa do jogo tem uma chave só, em qualquer aba."""

from __future__ import annotations

from functools import lru_cache

from . import arma_data, emblema_data, extra_data, rota, srank_data, tesouro_data, trofeu_data
from .rota_base import itens


def chave(tipo: str, id: str) -> str:
    return f"{tipo}:{id}"


def chave_na_rota(parada: dict, tipo: str, id: str) -> str:
    """O id do passo só é único dentro da parada, por isso leva o nome dela."""
    return chave(tipo, f"{parada['id']}.{id}" if tipo == "passo" else id)


def chaves_da_parada(parada: dict) -> list[str]:
    return [chave_na_rota(parada, tipo, i) for tipo, i in itens(parada)]


@lru_cache(maxsize=1)
def chaves_por_tipo() -> dict[str, tuple[str, ...]]:
    tipos = {
        "emblema": [e[0] for e in emblema_data.EMBLEMAS],
        "tesouro": [t[0] for t in tesouro_data.TESOUROS],
        "arma": [a[0] for a in arma_data.ARMAS],
        "max": arma_data.MELHORAM,
        "ovo": [o[0] for o in extra_data.OVOS],
        "figura": [f[0] for f in extra_data.FIGURAS],
        "roupa": [r[0] for r in extra_data.ROUPAS],
        "srank": [m[0] for m in srank_data.METAS],
        "pro": list(trofeu_data.CAPITULOS),
        "trofeu": [t[0] for t in trofeu_data.TROFEUS],
        "passo": [f"{p['id']}.{i}" for p in rota.PARADAS for tipo, i in itens(p) if tipo == "passo"],
    }
    return {tipo: tuple(chave(tipo, i) for i in ids) for tipo, ids in tipos.items()}


@lru_cache(maxsize=1)
def todas() -> tuple[str, ...]:
    return tuple(dict.fromkeys(c for grupo in chaves_por_tipo().values() for c in grupo))


def limpar_importado(bruto) -> set[str]:
    """Aceita a lista de chaves ou {chave: true}. Chave desconhecida fica de fora."""
    if isinstance(bruto, dict):
        bruto = [k for k, v in bruto.items() if v]
    if not isinstance(bruto, (list, tuple, set)):
        return set()
    return {x for x in bruto if isinstance(x, str)} & set(todas())
