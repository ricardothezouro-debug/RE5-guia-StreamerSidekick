"""Figuras, roupas e ovos."""

from __future__ import annotations

_CAP = {1: "1-2", 2: "2-3", 3: "3-3", 4: "4-2", 5: "5-3", 6: "6-3"}

# (id, nome, depois de terminar, emblemas que precisa)
_FIG = [
    ("dechant", "DeChant", 1, 5), ("kirk", "Kirk", 1, 5), ("reynard", "Reynard", 1, 5),
    ("town-a", "Majini (Town A)", 1, 0), ("town-d", "Majini (Town D)", 1, 0),
    ("agitator", "Majini (Agitator)", 1, 5), ("big-man", "Big Man Majini", 1, 5),
    ("executioner", "Executioner Majini", 1, 10),
    ("irving", "Irving", 2, 10), ("dave", "Dave", 2, 5), ("town-b", "Majini (Town B)", 2, 0),
    ("town-c", "Majini (Town C)", 2, 0), ("cephalo", "Majini (Cephalo)", 2, 5),
    ("chainsaw", "Chainsaw Majini", 2, 10), ("motorcycle", "Motorcycle Majini", 2, 5),
    ("popokarimu", "Popokarimu", 2, 10), ("ndesu", "Ndesu", 2, 10),
    ("josh", "Josh", 3, 10), ("wetlands-a", "Majini (Wetlands A)", 3, 0),
    ("wetlands-c", "Majini (Wetlands C)", 3, 0), ("crocodile", "Crocodile", 3, 5),
    ("irving-transformed", "Irving (Transformed)", 3, 5),
    ("wetlands-b", "Majini (Wetlands B)", 4, 0), ("giant", "Giant Majini", 4, 10),
    ("kipepeo", "Kipepeo", 4, 0), ("bui-kichwa", "Bui Kichwa", 4, 0), ("adjule", "Adjule", 4, 5),
    ("jill", "Jill (Brainwashed)", 5, 10), ("wesker", "Wesker", 5, 10), ("excella", "Excella", 5, 10),
    ("base-a", "Majini (Base A)", 5, 0), ("base-b", "Majini (Base B)", 5, 0),
    ("uroboros", "Uroboros", 5, 10), ("licker", "Licker β", 5, 5), ("u-8", "U-8", 5, 10),
    ("spencer", "Spencer", 6, 10), ("duvalia", "Majini (Duvalia)", 6, 5), ("reaper", "Reaper", 6, 5),
    ("gatling-majini", "Gatling Gun Majini", 6, 10), ("aheri", "Uroboros Aheri", 6, 30),
]
FIGURAS = [("chris-bsaa", "Chris (BSAA)", "De graça, desde o começo."),
           ("sheva-bsaa", "Sheva (BSAA)", "De graça, desde o começo.")]
FIGURAS += [(i, nome, f"Depois do {_CAP[c]}" + (f", com {e} emblemas" if e else "") + ". 500 pontos.")
            for i, nome, c, e in _FIG]
FIGURAS += [
    ("chris-rare", "Chris (Rare)", "Jogo terminado e 25 emblemas. 500 pontos."),
    ("sheva-rare", "Sheva (Rare)", "Jogo terminado e 25 ou 30 emblemas, as fontes discordam. Com os 30 está garantida. 500 pontos."),
    ("jill-rare", "Jill (Rare)", "Rank A ou melhor em todos os capítulos. 500 pontos."),
    ("wesker-rare", "Wesker (Rare)", "Rank S em todos os capítulos. 500 pontos."),
]

ROUPAS = [
    ("chris-safari", "Chris: Safari", "Terminar o jogo."),
    ("chris-stars", "Chris: S.T.A.R.S.", "Terminar o jogo e ter 25 emblemas."),
    ("chris-warrior", "Chris: Warrior", "Já vem aberta no PS4."),
    ("chris-heavy-metal", "Chris: Heavy Metal", "Terminar o jogo. Uma fonte diz que já vem aberta."),
    ("sheva-clubbin", "Sheva: Clubbin'", "Terminar o jogo."),
    ("sheva-tribal", "Sheva: Tribal", "Terminar o jogo e ter os 30 emblemas."),
    ("sheva-business", "Sheva: Business", "Já vem aberta no PS4."),
    ("sheva-fairy-tale", "Sheva: Fairy Tale", "Terminar o jogo. Uma fonte diz que já vem aberta."),
]

# (id, nome, onde)
OVOS = [
    ("white", "Egg (White)", "3-1, Poultry Farm: o mais comum. Dois ficam nas prateleiras da direita. Cobras e aranhas também soltam."),
    ("brown", "Egg (Brown)", "3-1, Poultry Farm: menos comum, no mesmo lugar."),
    ("gold", "Egg (Gold)", "3-1, Poultry Farm: raro. Saia, entre de novo no capítulo e olhe as galinhas até vir."),
    ("rotten", "Rotten Egg", "Do 4-1 em diante, caindo por sorte de inimigo. As aranhas (Bui Kichwa) do começo do 4-1 são o lugar mais rápido."),
]

PONTOS = [
    "Exchange Points vêm do rank no fim do capítulo. Rank S: 1.000 no Amateur, 1.500 no Normal, 2.000 no Veteran e 2.500 no Professional.",
    "As 44 figuras pagas somam 22.000 pontos. As roupas não gastam pontos segundo uma fonte: compre todas assim mesmo, o troféu pede as oito.",
    "Faltou ponto? Repita 1-1, 1-2 ou 6-2 no Veteran com arma de munição infinita. São os mais curtos.",
    "The Mercenaries também dá pontos: até 5.000 por partida com rank SS.",
]
