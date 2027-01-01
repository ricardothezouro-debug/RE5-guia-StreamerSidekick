"""A rota inteira, em ordem, e onde cada item aparece."""

from __future__ import annotations

from .rota_1 import PARADAS as _P1
from .rota_2 import PARADAS as _P2
from .rota_3 import PARADAS as _P3
from .rota_base import itens

PARADAS = [*_P1, *_P2, *_P3]
POR_ID = {p["id"]: p for p in PARADAS}
FASES = list(dict.fromkeys(p["fase"] for p in PARADAS))
_ONDE = {(tipo, i): p["id"] for p in PARADAS for tipo, i in itens(p)}


def parada_de(tipo: str, item_id: str) -> str:
    """Id da parada onde o item tem caixa, ou "" se não estiver na rota."""
    return _ONDE.get((tipo, item_id), "")
