"""O que o rank S pede em cada capítulo. Vale igual em qualquer dificuldade."""

from __future__ import annotations

# (capítulo, inimigos, minutos)
METAS = [
    ("1-1", 20, 12), ("1-2", 15, 13), ("2-1", 60, 23), ("2-2", 50, 22), ("2-3", 40, 9), ("3-1", 30, 18),
    ("3-2", 50, 19), ("3-3", 30, 19), ("4-1", 50, 23), ("4-2", 35, 16), ("5-1", 7, 12), ("5-2", 40, 22),
    ("5-3", 30, 38), ("6-1", 40, 26), ("6-2", 35, 23), ("6-3", 25, 22),
]
POR_CAPITULO = {c: (k, t) for c, k, t in METAS}


def meta(capitulo: str) -> str:
    inimigos, minutos = POR_CAPITULO[capitulo]
    return f"precisão de 70% ou mais, {inimigos} inimigos, nenhuma morte e até {minutos} minutos"


REGRAS = [
    "São quatro notas: precisão, inimigos, mortes e tempo. Para o S geral, mire no S das quatro.",
    "A dificuldade não muda a meta. Faça no Amateur, com uma arma bem melhorada.",
    "Precisão é o que mais falha. Use escopeta ou magnum de perto, não atire em caixa e vaso (use a faca), e evite metralhadora.",
    "Morreu? Não escolha Retry. Uma fonte diz que sair com Quit e voltar com Continue não conta a morte. Se aparecer morte no resultado, repita o capítulo.",
    "Os S podem vir em dias e dificuldades diferentes: o jogo guarda o melhor rank de cada capítulo.",
    "S em todos abre a figura Wesker (Rare). A ou melhor em todos abre Jill (Rare). As duas contam para They're ACTION Figures!.",
]
