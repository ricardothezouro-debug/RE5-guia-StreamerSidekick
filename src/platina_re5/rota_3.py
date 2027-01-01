"""Rota: entre as duas vezes, Professional e fim."""

from __future__ import annotations

from .arma_data import ARMAS, MELHORAM
from .extra_data import FIGURAS, ROUPAS
from .rota_base import P, V, X, itens, parada
from .rota_1 import PARADAS as _P1
from .rota_2 import PARADAS as _P2
from .srank_data import METAS
from .trofeu_data import CAPITULOS

F2 = "Entre as duas vezes: limpar o resto"
F3 = "Segunda vez: Professional"
F4 = "Platina"

_achadas = {i for p in _P1 + _P2 for t, i in itens(p) if t == "arma"}
_ABREM = ["m93r", "hydra", "m500", "gatling", "longbow"]
_loja = [a[0] for a in ARMAS if a[0] not in _achadas and a[0] not in _ABREM]
_PRIMEIRO = ["vz61", "s75", "m92f", "ithaca", "m29"]
_depois = [i for i in MELHORAM if i not in _PRIMEIRO and i not in _ABREM]

PARADAS = [
    parada("conferir", F2, "Conferir o que faltou",
           "Terminar no Veteran abre o Professional, o resto da loja e o Bonus Features.",
           avisos=[("dica", "Faça esta fase antes do Professional. Arma no máximo e munição infinita mudam a segunda vez inteira.")],
           trechos=[("Conferir", [
               P("conf-emblemas", "No Chapter Select, veja a conta de emblemas de cada capítulo. Faltou? A aba Emblemas diz qual é. Repita o capítulo até o fim."),
               P("conf-tesouros", "Na tela de tesouros, procure buraco na lista. Quatro espaços vazios no fim são normais: o troféu é a prova, não a tela."),
               P("conf-maletas", "Na aba Armas, veja se pegou todas as que se acham no caminho. Quase todas também vendem na loja."),
           ])]),

    parada("armas", F2, "Armas: comprar, melhorar e juntar as 27",
           "O maior gasto do jogo: perto de 1,4 milhão de ouro em melhorias.",
           avisos=[
               ("atencao", "Não venda arma nenhuma até o Stockpile aparecer. Precisa das 27 ao mesmo tempo."),
               ("atencao", "Antes de conferir o Stockpile, tenha guardado: Rocket Launcher, Hand Grenade, Incendiary Grenade, Flash Grenade e Proximity Bomb."),
               ("facil", "O ouro do chão vale o dobro no Professional, e quem joga bem lá paga boa parte das melhorias. Se cansar de juntar, termine esta parada depois da segunda vez: nada aqui se perde."),
           ],
           trechos=[
               ("Juntar ouro", [
                   P("farm", "Escolha um lugar da lista da aba Armas. O começo do 4-1 é o mais rápido e quase não tem luta. A volta das ilhas do 3-1 também serve, e dá mais uma chance de ovo dourado."),
                   P("vender", "Venda os tesouros. O troféu conta o que você já pegou, não o que está guardado."),
               ]),
               ("Melhorar primeiro: cada uma abre outra arma", V("max", *_PRIMEIRO)),
               ("Comprar o que abriu e o que só tem na loja", [*V("arma", *_loja), *V("arma", *_ABREM), X("stockpile")]),
               ("Melhorar o resto", [*V("max", *_depois), *V("max", "m93r", "hydra", "m500"), X("take-it-to-the-max")]),
           ]),

    parada("habilidade", F2, "Troféus de combate que sobraram",
           "No Amateur, com calma. Alguns já podem ter aparecido sozinhos: é só marcar.",
           avisos=[
               ("dica", "Os dois primeiros são com a Gatling Gun e o Longbow, que têm munição infinita. Por isso vêm depois das armas."),
               ("atencao", "Who Do You Trust? só sai sozinho, com a parceira controlada pelo jogo."),
           ],
           trechos=[
               ("1-1 no Amateur, na praça", [
                   X("crowd-control"), X("meat-shower"), X("baptism-by-fire"), X("stop-drop-roll"), X("cattle-prod"),
               ]),
               ("1-1 no Amateur, jogando com a Sheva", [X("bulls-eye")]),
               ("2-1 no Amateur", [X("egg-on-your-face")]),
               ("Com a parceira, no Veteran", [X("a-friend-in-need"), X("lifeguard"), X("who-do-you-trust")]),
           ]),

    parada("srank", F2, "Rank S nos 16 capítulos",
           "Abre Wesker (Rare) e Jill (Rare), e enche a carteira de Exchange Points.",
           avisos=[
               ("dica", "Faça no Amateur. A meta é a mesma em qualquer dificuldade. Veja as regras na aba Rank S."),
               ("atencao", "Não precisa repetir o que já veio com S no Veteran."),
           ],
           trechos=[("Um por capítulo", V("srank", *(m[0] for m in METAS)))]),

    parada("extras", F2, "Figuras e roupas",
           "Tudo em Bonus Features, no menu principal. São 22.000 pontos em figuras.",
           avisos=[("dica", "Com o jogo terminado, os 30 emblemas e os 16 ranks S, tudo aqui está liberado. Falta só ponto.")],
           trechos=[
               ("Roupas", [*V("roupa", *(r[0] for r in ROUPAS)), X("all-dressed-up")]),
               ("Figuras", [*V("figura", *(f[0] for f in FIGURAS)), X("action-figures")]),
           ]),

    parada("professional", F3, "Professional: os 16 capítulos",
           "Terminar os 16 capítulos no Professional. Podem ser em qualquer ordem.",
           avisos=[
               ("dica", "Nenhum coletável novo aqui. Pode passar direto pelas ilhas de tesouro do 3-1 e fugir do Popokarimu do 4-1."),
               ("atencao", "Granada e mina não aparecem no mapa. Se o Stockpile ainda não saiu, não gaste as que você guardou."),
               ("facil", "Munição infinita em uma arma forte muda tudo. Os preços estão na aba Armas."),
           ],
           trechos=[("Terminado no Professional", [*V("pro", *CAPITULOS), X("war-hero")])]),
]
PARADAS.append(
    parada("platina", F4, "A platina", "Com os outros 50 na conta, ela aparece sozinha.",
           trechos=[("Último", [
               P("fim-conferir", "Faltou algum? Na aba Troféus, use o filtro dos que faltam. O botão Ver na rota leva direto ao ponto."),
               X("platinum"),
           ])]))
