"""Os 51 troféus do jogo base. O lugar de cada um na rota sai das paradas, não daqui."""

from __future__ import annotations

PLATINA, OURO, PRATA, BRONZE = "platina", "ouro", "prata", "bronze"
G_FIM, G_CAP, G_COL, G_DUPLA, G_LUTA = "Dificuldades", "Capítulos", "Coleção", "Parceiro", "Combate"

CAPITULOS = ("1-1", "1-2", "2-1", "2-2", "2-3", "3-1", "3-2", "3-3", "4-1", "4-2", "5-1", "5-2", "5-3",
             "6-1", "6-2", "6-3")

# (id, nome, tier, grupo, o que pede)
TROFEUS = [
    ("platinum", "RESIDENT EVIL 5 Platinum Trophy", PLATINA, G_FIM, "Todos os outros 50 troféus do jogo base. Os das DLCs e do Versus não contam."),
    ("war-hero", "War Hero", OURO, G_FIM, "Todos os capítulos no Professional."),
    ("veteran", "Veteran", PRATA, G_FIM, "Todos os capítulos no Veteran."),
    ("soldier", "Soldier", BRONZE, G_FIM, "Todos os capítulos no Normal. Terminar no Veteran também dá."),
    ("recruit", "Recruit", BRONZE, G_FIM, "Todos os capítulos no Amateur. Terminar no Veteran também dá."),
]
TROFEUS += [(f"cap-{c}", f"Completed Chapter {c[0]} - {c[2]}", BRONZE, G_CAP, f"Terminar o capítulo {c} em qualquer dificuldade.")
            for c in CAPITULOS]
TROFEUS += [
    ("badge-of-honor", "Badge of Honor", PRATA, G_COL, "Os 30 BSAA Emblems."),
    ("museum", "They Belong in a Museum", PRATA, G_COL, "Os 50 tesouros diferentes. Pode vender depois de pegar."),
    ("stockpile", "Stockpile", PRATA, G_COL, "As 27 armas ao mesmo tempo no Item Management."),
    ("take-it-to-the-max", "Take It to the Max", PRATA, G_COL, "As 18 armas que melhoram, todas no máximo."),
    ("action-figures", "They're ACTION Figures!", PRATA, G_COL, "As 46 figuras."),
    ("all-dressed-up", "All Dressed Up", PRATA, G_COL, "As 8 roupas do Bonus Features."),
    ("egg-hunt", "Egg Hunt", BRONZE, G_COL, "Os 4 tipos de ovo ao mesmo tempo no inventário."),
    ("who-do-you-trust", "Who Do You Trust?", PRATA, G_DUPLA, "Ganhar a confiança da parceira controlada pelo jogo. Jogue sozinho: as fontes discordam se vale com outra pessoa."),
    ("a-friend-in-need", "A Friend in Need", BRONZE, G_DUPLA, "Salvar o parceiro 10 vezes com HELP na tela."),
    ("lifeguard", "Lifeguard", BRONZE, G_DUPLA, "Salvar o parceiro 10 vezes com DYING na tela."),
    ("the-works", "The Works", BRONZE, G_DUPLA, "Combo completo de três golpes corpo a corpo, alternando os dois personagens."),
    ("masters-of-removing", "Masters of Removing", BRONZE, G_DUPLA, "Arrancar o aparelho do peito da Jill com ela em pé, segurada pelo parceiro."),
    ("lead-aspirin", "Lead Aspirin", PRATA, G_LUTA, "Matar um Majini com tiro na cabeça enquanto ele pula."),
    ("be-the-knife", "Be the Knife", PRATA, G_LUTA, "Rebater uma flecha com a faca."),
    ("drive-by", "Drive By", PRATA, G_LUTA, "Parar um caminhão blindado matando o motorista."),
    ("exploding-heads", "Exploding Heads", BRONZE, G_LUTA, "Matar 20 inimigos com tiro na cabeça."),
    ("a-cut-above", "A Cut Above", BRONZE, G_LUTA, "Matar 5 inimigos com a faca."),
    ("cattle-prod", "Cattle Prod", BRONZE, G_LUTA, "Matar 30 inimigos com o Stun Rod."),
    ("crowd-control", "Crowd Control", BRONZE, G_LUTA, "Matar 30 inimigos com a Gatling Gun."),
    ("bulls-eye", "Bull's-eye", BRONZE, G_LUTA, "Matar 30 inimigos com o Longbow."),
    ("get-physical", "Get Physical", BRONZE, G_LUTA, "Matar 20 inimigos com golpes corpo a corpo."),
    ("fireworks", "Fireworks", BRONZE, G_LUTA, "Atirar em um Molotov, dinamite ou granada do inimigo."),
    ("meat-shower", "Meat Shower", BRONZE, G_LUTA, "Matar 3 Majini com uma só granada ou mina."),
    ("go-into-the-light", "Go into the Light", BRONZE, G_LUTA, "Matar 2 inimigos com uma só Flash Grenade."),
    ("ride-the-lightning", "Ride the Lightning", BRONZE, G_LUTA, "Matar um Majini com o choque de um transformador."),
    ("stop-drop-roll", "Stop, Drop, & Roll", BRONZE, G_LUTA, "Matar 3 Majini de uma vez pondo fogo em galões de óleo."),
    ("baptism-by-fire", "Baptism by Fire", BRONZE, G_LUTA, "Matar 3 Majini de uma vez com a explosão de um barril ou botijão."),
    ("bad-blood", "Bad Blood", BRONZE, G_LUTA, "Machucar Wesker o bastante na primeira luta para ele ir embora."),
    ("egg-on-your-face", "Egg on Your Face", BRONZE, G_LUTA, "Matar um Majini com um Rotten Egg."),
    ("heart-stopper", "Heart Stopper", BRONZE, G_LUTA, "Matar um Licker β com uma facada no coração."),
]
TOTAIS = {PLATINA: 1, OURO: 1, PRATA: 11, BRONZE: 38}

# Como fazer, para os que não saem sozinhos.
DICAS: dict[str, tuple[str, ...]] = {
    "a-cut-above": ("Na casa da praça do 1-1, fique ao lado da janela por onde eles pulam e use só a faca. Cinco bastam.",
                    "Não deu? Os peixes do 3-1 e as aranhas do 4-1 também contam, sem risco."),
    "ride-the-lightning": ("Na praça do 1-1, o transformador fica no poste do canto sudoeste do mercado. Espere um Majini passar embaixo e atire nele.",
                           "Segunda chance: 2-1, em cima do pé da escada da luta com o Chainsaw Majini."),
    "fireworks": ("Vale acertar na mão do inimigo, no ar ou no chão. A dinamite é a mais fácil: ela fica um instante no chão antes de explodir.",),
    "get-physical": ("Atire na cabeça ou no joelho. Quando o Majini cambalear, chegue perto e aperte quadrado. O golpe precisa matar.",),
    "be-the-knife": ("Os arqueiros do 2-2 atiram na janela do escritório onde está a Dragunov. Fique longe, com a faca levantada, e corte quando a flecha sair.",
                     "Outro lugar: a ponte do 2-1. Deixe só um arqueiro vivo, a uns 5 passos."),
    "exploding-heads": ("A Dragunov que você acabou de pegar resolve. São 20 no total, não precisa ser em seguida.",),
    "drive-by": ("Tire a chapa do lado do caminhão a tiros e acerte o motorista. O segundo caminhão da direita é o mais fácil. Errou? É só recomeçar do checkpoint.",),
    "lead-aspirin": ("Na vila do 3-1, os Majini do pântano atacam pulando. Use escopeta: acerte a cabeça com ele no ar.",
                     "Também vale com os que pulam das plataformas."),
    "egg-hunt": ("Os quatro no inventário ao mesmo tempo. Não jogue nem coma o Rotten Egg antes de o troféu aparecer.",
                 "Faltou o dourado? Deixe para depois: repita o 3-1 só até a ilha do meio. Costuma vir em 2 ou 3 tentativas."),
    "go-into-the-light": ("Espere as aranhas (Bui Kichwa) juntarem e jogue uma Flash Grenade no meio. A luz mata elas.",
                          "Outro lugar: a sala grande da mina do 2-2, com os Cephalo."),
    "heart-stopper": ("Derrube o Licker de costas e aperte quadrado perto dele. O jeito mais certo é escopeta de muito perto, de cima para baixo, na cabeça.",
                      "Acid Rounds do Grenade Launcher na cabeça também viram ele. Use os dois primeiros do 5-1, que vêm sozinhos."),
    "bad-blood": ("Saia da vista dele e espere atrás de uma quina, com as costas na parede. De surpresa, dê 2 ou 3 tiros de magnum.",
                  "Quando ele cambalear, corra até ele e faça os golpes que aparecem na tela. Ou atire um foguete: ele segura, e você atira no foguete."),
    "masters-of-removing": ("Flash Grenade ajuda a Sheva a segurar a Jill. Com ela presa em pé, atire no aparelho: uns 7 tiros no total, com qualquer arma.",
                            "Para ela parar, chame com círculo e chegue por trás. Arranque com ela em pé: no chão o troféu não sai."),
    "the-works": ("Há uma Flash Grenade no canto, no fim do trecho sul do Side Deck. Antes de entrar ali, tire as armas da Sheva. Jogue a Flash Grenade no Big Man e comece o combo.",
                  "Chris dá o primeiro golpe, a Sheva o segundo, o Chris o terceiro. Use o golpe que a tela oferecer.",
                  "Não deu? No 2-1, no Veteran, o Big Man do quintal aguenta os três golpes. No Amateur o alvo morre antes."),
    "crowd-control": ("Equipe a Gatling Gun no Chris e segure na porta da casa. Trinta mortes, e a horda da praça dá conta.",),
    "meat-shower": ("Deixe juntar na porta ou no portão e jogue uma Hand Grenade.",),
    "baptism-by-fire": ("Barril vermelho ou botijão da praça. Espere três passarem perto e atire. O alcance é grande.",),
    "stop-drop-roll": ("São os galões de óleo do lado sul do mercado, não os barris. Atire com três Majini já em cima deles.",
                       "Eles têm de morrer do fogo, por isso Amateur. Se entrarem no fogo depois, não conta."),
    "cattle-prod": ("Com o Stun Rod, na mesma praça: bata até cair. Costuma precisar repetir o capítulo uma vez.",
                    "Os peixes do 3-1 também contam e não atacam."),
    "bulls-eye": ("Escolha a Sheva ao começar o capítulo: abre depois de terminar o jogo. Equipe o Longbow e faça 30 mortes na praça.",),
    "egg-on-your-face": ("Leve um Rotten Egg. No Amateur, um ovo mata um arqueiro do 2-1. O melhor é usar um segundo ovo, depois do Egg Hunt.",),
    "a-friend-in-need": ("Tire as armas da Sheva no 4-1 e deixe as aranhas agarrarem. Chegue perto e aperte o botão de ajuda. Dez vezes.",),
    "lifeguard": ("Sheva sem arma, em dificuldade alta, na praça do 1-1. Quando aparecer DYING, corra e aperte círculo. Dez vezes.",
                  "Fique perto: se demorar, é Game Over."),
    "who-do-you-trust": ("No começo do 1-2, leve só First Aid Spray, com a Sheva também. Se não houver um transformador já caído no chão, derrube o do poste a tiros.",
                         "Encoste nele e passe a faca: o choque machuca você. Ela cura, você aperta círculo para agradecer. Repita até aparecer."),
    "war-hero": ("Os capítulos podem ser feitos em qualquer ordem. A aba Mais fácil diz o que mais ajuda.",),
}
