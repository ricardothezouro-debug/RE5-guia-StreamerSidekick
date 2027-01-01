"""Forma de uma parada da rota.

Uma parada é dividida em trechos, com o nome da área. Cada trecho é uma lista
em ordem de caminho. A rota não ensina a passar de fase: passo só existe quando
é o que faz um coletável ou troféu sair. O texto e a foto do coletável moram na lista própria, e a caixa marcada é a mesma nas outras abas.
"""

from __future__ import annotations

# "perdivel" fica sempre à vista, mesmo com a parada fechada.
TIPOS_DE_AVISO = ("perdivel", "atencao", "dica", "facil")


def P(id: str, texto: str) -> tuple:
    """Passo: algo para fazer, com caixa."""
    return ("passo", id, texto)


def E(numero: int) -> tuple:
    return ("emblema", f"e{numero}")


def T(id: str) -> tuple:
    return ("tesouro", id)


def A(id: str) -> tuple:
    return ("arma", id)


def O(id: str) -> tuple:
    return ("ovo", id)


def X(id: str) -> tuple:
    return ("trofeu", id)


def V(tipo: str, *ids: str) -> list[tuple]:
    """Vários do mesmo tipo em seguida."""
    return [(tipo, i) for i in ids]


def parada(id: str, fase: str, titulo: str, objetivo: str, *, trechos=(), avisos=(),
           ouro=(), capitulo: str = "") -> dict:
    return {
        "id": id, "fase": fase, "titulo": titulo, "objetivo": objetivo, "capitulo": capitulo,
        "trechos": [(nome, list(itens)) for nome, itens in trechos],
        "avisos": list(avisos),   # (tipo, texto)
        "ouro": list(ouro),       # (nome, onde, número da foto)
    }


def itens(p: dict) -> list[tuple[str, str]]:
    """Tudo que tem caixa na parada, em ordem: (tipo, id)."""
    return [(i[0], i[1]) for _nome, lista in p["trechos"] for i in lista]
