"""As 27 armas do troféu Stockpile, preço, melhoria e o que cada uma abre."""

from __future__ import annotations

PISTOLA, DOZE, METRALHADORA, RIFLE, MAGNUM, ESPECIAL, GRANADA = (
    "Pistolas", "Escopetas", "Metralhadoras", "Rifles", "Magnums", "Especiais", "Granadas e minas")
TIPOS = (PISTOLA, DOZE, METRALHADORA, RIFLE, MAGNUM, ESPECIAL, GRANADA)

# (id, nome na tela, tipo, onde se consegue, preço na loja, ouro para melhorar tudo, o que abre no máximo)
# Preço 0: as fontes discordam do valor ou a loja pode não vender. Melhoria 0: não melhora.
ARMAS = [
    ("m92f", "M92F", PISTOLA, "1-1, Butcher's Shop: maleta prateada na mesa. A Sheva precisa estar dentro da sala.", 2000, 82500, "M93R na loja"),
    ("p8", "H&K P8", PISTOLA, "Só na loja, depois do 3-1.", 4000, 84000, ""),
    ("p226", "SIG P226", PISTOLA, "Só na loja, depois do 5-1.", 4000, 81000, ""),
    ("m93r", "M93R", PISTOLA, "Só na loja, depois de melhorar a M92F até o fim.", 30000, 86000, ""),
    ("ithaca", "Ithaca M37", DOZE, "1-2, Old Building: na parede da casa da porta trancada. A chave é a que a Sheva busca no Assist Jump.", 2000, 70000, "Hydra na loja"),
    ("m3", "M3", DOZE, "3-3, passarela sul do segundo portão: maleta no banco, do lado da cabine.", 4000, 49000, ""),
    ("jail-breaker", "Jail Breaker", DOZE, "6-1, Stairwell B: maleta no último andar da escada, lá embaixo.", 4000, 85000, ""),
    ("hydra", "Hydra", DOZE, "Só na loja, depois de melhorar a Ithaca M37 até o fim.", 30000, 94000, ""),
    ("vz61", "VZ61", METRALHADORA, "1-1, Market: maleta do canto nordeste, perto do portão fechado.", 2000, 75000, "Gatling Gun na loja, com o jogo terminado"),
    ("mp5", "H&K MP5", METRALHADORA, "2-1, primeiro armazém: maleta em cima do pneu.", 2000, 73000, ""),
    ("ak-74", "AK-74", METRALHADORA, "5-1, Monitor Room: maleta no canto sudeste.", 4000, 67000, ""),
    ("sig-556", "SIG 556", METRALHADORA, "5-2, South Steps: maleta no banco, perto do emblema da caçamba.", 4000, 71000, ""),
    ("s75", "S75", RIFLE, "2-1, East Warehouse do porto, o galpão de portão vermelho: maleta no meio da sala.", 2000, 92000, "Longbow na loja, com o jogo terminado"),
    ("dragunov", "Dragunov SVD", RIFLE, "2-2, Office Cabin: armário do canto sudoeste do 2F. Antes de abrir, mate da janela quem está na metralhadora: ali ele acerta você.", 4000, 62000, ""),
    ("psg-1", "H&K PSG-1", RIFLE, "5-3, Power Room: maleta do canto sudoeste.", 4000, 64000, ""),
    ("m29", "S&W M29", MAGNUM, "3-1, centro da vila: no chão, do lado do corpo, embaixo da plataforma. Pegar dispara a emboscada.", 4000, 78000, "S&W M500 na loja"),
    ("l-hawk", "L. Hawk", MAGNUM, "5-3, segunda câmara dos caixões, durante a luta com Wesker. Precisa da Sheva para abrir.", 5000, 71000, ""),
    ("m500", "S&W M500", MAGNUM, "Só na loja, depois de melhorar a S&W M29 até o fim.", 30000, 89000, ""),
    ("grenade-launcher", "Grenade Launcher", ESPECIAL, "4-1, labirinto: desça as escadas, esquerda e esquerda de novo. Maleta prateada.", 0, 0, ""),
    ("rocket-launcher", "Rocket Launcher", ESPECIAL, "3-1, navio naufragado: maleta na ponta nordeste. Dá para pegar outro repetindo o capítulo.", 10000, 0, ""),
    ("stun-rod", "Stun Rod", ESPECIAL, "Só na loja. Aparece depois do 2-3 ou do 3-1, as fontes discordam.", 3000, 0, ""),
    ("gatling", "Gatling Gun", ESPECIAL, "Só na loja, com a VZ61 no máximo e o jogo terminado. Só o Chris usa.", 50000, 0, ""),
    ("longbow", "Longbow", ESPECIAL, "Só na loja, com a S75 no máximo e o jogo terminado. Só a Sheva usa.", 50000, 0, ""),
    ("hand-grenade", "Hand Grenade", GRANADA, "1-1, Public Assembly: três no chão do 3F da casa, uma no Storehouse 2 e uma na estante do Slaughterhouse. Não existem no Professional.", 0, 0, ""),
    ("incendiary-grenade", "Incendiary Grenade", GRANADA, "1-1, Public Assembly: no armário do Storehouse 2, do lado da Hand Grenade. Não existe no Professional.", 0, 0, ""),
    ("flash-grenade", "Flash Grenade", GRANADA, "2-2, sala grande da mina: no meio das caveiras do túnel pequeno do lado oeste, 1F. Não existe no Professional.", 0, 0, ""),
    ("proximity-bomb", "Proximity Bomb", GRANADA, "2-2, área do Popokarimu: duas no chão do barraco de metal do lado oeste. Pegue durante a luta, antes de matar ele, e guarde uma. Não existem no Professional.", 0, 0, ""),
]
MELHORAM = [a[0] for a in ARMAS if a[5]]
CUSTO_TOTAL = sum(a[5] for a in ARMAS)

REGRAS_STOCKPILE = [
    "O troféu pede as 27 no Item Management AO MESMO TEMPO: 23 armas mais Hand Grenade, Incendiary Grenade, Flash Grenade e Proximity Bomb.",
    "Por isso: não venda nenhuma arma, e guarde um Rocket Launcher, uma granada de cada tipo e uma mina até o troféu aparecer.",
    "Ovos e as armas exclusivas do The Mercenaries não contam.",
]
REGRAS_MAX = [
    f"São 18 armas. Somando tudo, cerca de {CUSTO_TOTAL:,} de ouro.".replace(",", "."),
    "Grenade Launcher, Rocket Launcher, Stun Rod, Gatling Gun e Longbow não têm melhoria.",
    "Ordem que rende: uma arma para usar sempre, depois VZ61 e S75 (abrem Gatling e Longbow), M92F, Ithaca M37 e S&W M29 (abrem M93R, Hydra e S&W M500), e o resto por último.",
    "Hand Grenade, Incendiary e Flash aparecem na loja segundo uma fonte, e outra diz que não. Não conte com isso: guarde as que achar.",
]
# (arma, pontos) no Bonus Features, com a arma no máximo e o jogo terminado. Não conta para troféu.
MUNICAO_INFINITA = [
    "Não conta para troféu, mas muda a segunda vez. Precisa da arma melhorada até o fim e do jogo terminado.",
    "Compre em Bonus Features com Exchange Points e ligue em Special Settings. Ao começar o capítulo, confira se Infinite Ammo está ligado também.",
    "Preço em pontos: M92F e VZ61 3.000; Ithaca M37 4.000; H&K P8, SIG P226 e H&K MP5 5.000; M3 e Jail Breaker 6.000; AK-74, SIG 556, rifles, S&W M29 e L. Hawk 7.500; M93R, Hydra e S&W M500 10.000. Uma fonte mais antiga cita o dobro: confira na tela.",
    "Gatling Gun e Longbow já vêm com munição infinita.",
    "Rocket Launcher infinito: o jogo inteiro em menos de 5 horas, somando os capítulos de uma mesma dificuldade. Também não conta para troféu.",
    "Com Infinite Ammo ligado os troféus continuam saindo.",
]
OURO = [
    "3-1, pântano: a volta das ilhas rende perto de 19.000 em 8 minutos. Não pegue as placas, para não chamar inimigo. Depois saia e recomece o capítulo.",
    "4-1, do começo até os baús da armadilha: perto de 16.000 em 5 minutos, com quase nenhum inimigo. Recomece pelo Chapter Select: o Continue volta depois da caverna.",
    "5-2, corredores dos Licker β: perto de 12.000 em 2 minutos, com arma de munição infinita.",
    "5-3, sala do trono: perto de 9.500 em 3 minutos.",
    "3-2, último cais: a maleta do fundo vale 3.000, ou 6.000 no Professional, em uns 30 segundos.",
    "2-1, começo: perto de 1.000 em 2 minutos. Só vale bem no início do jogo.",
    "No Professional o ouro do chão vale o dobro. Tesouro vale o mesmo.",
]
