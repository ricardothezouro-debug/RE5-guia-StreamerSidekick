"""Rota: entre as duas vezes, Professional e fim."""

from __future__ import annotations

from .arma_data import ARMAS, MELHORAM
from .extra_data import FIGURAS, ROUPAS
from .rota_base import P, V, X, itens, parada
from .rota_1 import PARADAS as _P1
from .rota_2 import PARADAS as _P2
from .srank_data import METAS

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

    parada("pro-antes", F3, "Antes do Professional",
           "O que muda e o que levar.",
           avisos=[
               ("pro", "Quase todo golpe deixa você em DYING ou mata na hora, e o parceiro morre em 2 ou 3 segundos. Você causa um pouco menos de dano."),
               ("pro", "Não há munição fixa em mesa e armário, nem granada pelo mapa, e inimigo não solta erva. Os barris continuam com itens."),
               ("pro", "Nas cenas de botão, o primeiro botão apertado vale e a ordem muda. Espere ver o botão na tela."),
           ],
           trechos=[("Preparar", [
               P("pro-infinito", "Se tiver, ligue Infinite Ammo em Special Settings, e confira de novo na tela de começar o capítulo."),
               P("pro-armas", "Leve uma pistola com perfuração, uma escopeta forte e uma magnum ou rifle, todas no máximo. Dê à Sheva o Longbow ou um rifle com munição infinita."),
               P("pro-cura", "Deixe a Sheva com First Aid Spray e fique perto dela. Caiu em DYING? Aperte círculo sem parar: ela vem mais rápido."),
               P("pro-check", "Em cada checkpoint dá para sair, arrumar o inventário na loja e voltar. Use antes de cada trecho difícil."),
           ])]),
]

# (capítulo, nome, o que muda no Professional)
_PRO = [
    ("1-1", "Civilian Checkpoint", "Não há granada no mapa. Na praça, saia da casa e lute de um canto. Quando o Executioner derrubar o portão, corra, suba a primeira escada à direita e segure lá de cima, olhando a passarela."),
    ("1-2", "Public Assembly", "Enquanto a Sheva busca a chave, espere no beco atrás da escada, com as costas na parede. O Uroboros pode pedir duas queimas na fornalha."),
    ("2-1", "Storage Facility", "No porto, depois do portão, suba a escada da direita e encoste na parede da esquerda até o helicóptero chegar. Chainsaw Majini: só de longe."),
    ("2-2", "Train Station", "Os cães têm mais vida: não conte com o explosivo do chão. Na porta da manivela, gire, vire para trás e depois entre no nicho da esquerda. Não há mina no barraco do Popokarimu: traga as suas ou um Rocket Launcher."),
    ("2-3", "Savanna", "O mais difícil da lista. Ndesu: mate os Majini dos lados antes de mirar nele, deixe a arma esfriar quando ele cambalear e não gaste o barril à toa. Exploda o barril quando ele levantar a pedra ou mostrar o parasita grande."),
    ("3-1", "Marshlands", "Não precisa ir às ilhas de tesouro: pegue só as quatro placas. O Rocket Launcher do navio continua valendo a parada."),
    ("3-2", "Execution Ground", "A moto-serra mata na hora. Mate os Chainsaw Majini de cima da plataforma, um por vez. Na defesa do Josh, cuide das janelas do norte."),
    ("3-3", "Oil Field", "Irving: leve cura, a vida que conta é a sua. Um Rocket Launcher na boca dele encurta muito a luta."),
    ("4-1", "Caves", "Não há Flash Grenade nos vasos. Aqui pode fugir do Popokarimu: o Soul Gem já está com você."),
    ("4-2", "Worship Area", "O raio já matava na hora antes: nada muda nele. Giant Majini de longe, com rifle."),
    ("5-1", "Underground Garden", "Passe andando pelos Licker que não ouviram você. U-8: leve três Hand Grenade suas ou um Rocket Launcher."),
    ("5-2", "Experimental Facility", "Reaper mata em um agarrão. Uroboros Mkono: lute nas quinas e deixe o lança-chamas com a Sheva."),
    ("5-3", "Uroboros Research Facility", "Com Wesker, basta aguentar: corra pelos corredores do andar de cima até ele ir embora. Jill continua não podendo morrer."),
    ("6-1", "Ship Deck", "Gatling Gun Majini: fique atrás de algo sólido, atordoe com escopeta ou magnum e só então chegue perto para o golpe. Os de lança-foguetes, no fim, de longe."),
    ("6-2", "Main Deck", "Na fuga, olhe o botão antes de apertar. Aheri: laser no núcleo grande, e Incendiary Grenade nos pedaços que se soltam, se tiver."),
    ("6-3", "Bridge Deck", "Nas lutas do Wesker, um golpe já derruba: no hangar, distância e luz apagada, e só um foguete: a munição extra da plataforma não existe aqui. No vulcão, espere cada botão aparecer."),
]
PARADAS += [
    parada(f"pro-{c.replace('-', '')}", F3, f"{c} {nome}", "Terminar o capítulo no Professional. Nenhum coletável novo.",
           capitulo=c, avisos=[("pro", dica)],
           trechos=[("Professional", [("pro", c)] + ([X("war-hero")] if c == "6-3" else []))])
    for c, nome, dica in _PRO
]
PARADAS.append(
    parada("platina", F4, "A platina", "Com os outros 50 na conta, ela aparece sozinha.",
           trechos=[("Último", [
               P("fim-conferir", "Faltou algum? Na aba Troféus, use o filtro dos que faltam. O botão Ver na rota leva direto ao ponto."),
               X("platinum"),
           ])]))
