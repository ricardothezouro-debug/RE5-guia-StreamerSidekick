"""Rota: capítulos 4-1 a 6-3, na primeira vez."""

from __future__ import annotations

from .rota_1 import F1
from .rota_base import A, E, O, P, T, V, X, parada

PARADAS = [
    parada("c4-1", F1, "4-1 Caves", "3 emblemas, 8 tesouros, Grenade Launcher, o ovo podre e um chefe que dá para pular, mas que solta tesouro.",
           capitulo="4-1",
           avisos=[
               ("perdivel", "O jogo deixa você fugir do Popokarimu no fim do labirinto. Mate: ele solta o Soul Gem, que não aparece em outro lugar."),
               ("perdivel", "Quando o chão cair, são TRÊS baús, um em cada túnel (oeste, leste e sul). Abra os três antes de seguir pelo norte."),
               ("dica", "Traga duas Flash Grenade: uma para o troféu das aranhas e outra para guardar. Nos vasos do começo também tem."),
           ],
           trechos=[
               ("Caves", [
                   X("go-into-the-light"),
                   O("rotten"),
                   X("egg-hunt"),
                   T("topaz-trilliant"),
                   E(19),
               ]),
               ("Ancient Village, parte alta", [
                   T("topaz-square"),
               ]),
               ("Ancient Village, parte baixa", [
                   T("emerald-trilliant"), T("sapphire-trilliant"), T("ruby-trilliant"),
                   E(20),
               ]),
               ("Labyrinth", [
                   E(21),
                   A("grenade-launcher"),
                   T("idol-gold"),
                   T("ruby-oval"),
                   T("soul-gem"),
                   X("cap-4-1"),
               ]),
           ],
           ouro=[("Sapphire (Pear)", "No teto do nicho do baú do Topaz (Trilliant). Vire para trás antes de descer.", 106),
                 ("Emerald (Pear)", "Na primeira tocha, logo depois da ponte.", 108),
                 ("Sapphire (Square)", "Na segunda tocha.", 109),
                 ("Ruby (Pear)", "Na caveira da direita, antes da porta de pedra.", 110),
                 ("Sapphire (Pear)", "Na caveira da esquerda, no mesmo lugar.", 111),
                 ("Topaz (Pear)", "Na tocha ao lado da porta.", 112),
                 ("Emerald (Pear)", "Passando a tumba cheia de ouro, porta da esquerda, na tocha.", 116),
                 ("Topaz (Pear)", "Depois da cena, na tocha da escada.", 117),
                 ("Sapphire (Pear)", "Sala da Tomb 2, na tocha do chão.", 118),
                 ("Ruby (Pear)", "Mesma sala, no corpo em pé dentro do caixão.", 119),
                 ("Sapphire (Square) e Sapphire (Pear)", "Dentro da tumba com ouro que a Sheva ajuda a abrir.", 120),
                 ("Emerald (Square)", "Labirinto, depois do Grenade Launcher: vire para trás e olhe para cima.", 128),
                 ("Sapphire (Square)", "Embaixo da estátua azul.", 129),
                 ("Emerald (Square)", "Embaixo da estátua verde.", 131),
                 ("Topaz (Square)", "No teto da plataforma do 3F.", 132),
                 ("Topaz (Square)", "Embaixo da estátua laranja.", 133),
                 ("Sapphire (Pear)", "Embaixo da estátua roxa de cima.", 134),
                 ("Ruby (Pear)", "Embaixo da estátua roxa de baixo.", 135)]),

    parada("c4-2", F1, "4-2 Worship Area", "1 emblema e 2 tesouros.",
           capitulo="4-2",
           avisos=[
               ("perdivel", "O emblema fica na terceira sala dos espelhos. Pegue ao chegar, antes de mexer em qualquer espelho: salinha do lado oposto ao elevador, em cima da porta, do lado de dentro."),
               ("perdivel", "Na terceira sala, com os três espelhos dos cantos para a direita abrem DUAS salas, com o Beetle (Gold) e o Idol (Gold). Entre nas duas antes de girar de novo."),
               ("atencao", "Não abra o baú do meio da terceira sala: é armadilha de aranhas."),
           ],
           trechos=[
               ("Worship Area", [
                   T("diamond-trilliant"),
               ]),
               ("Pyramid", [
                   E(22),
                   T("beetle-gold"),
                   X("cap-4-2"),
               ]),
           ],
           ouro=[("Topaz (Pear)", "Em cima da porta de entrada. Vire para trás assim que o capítulo começar.", 138),
                 ("Sapphire (Square)", "Corredor do raio, na tocha do terceiro recuo.", 139),
                 ("Sapphire (Pear)", "Depois do primeiro raio, na parede das ruínas à direita.", 140),
                 ("Emerald (Pear)", "Depois do segundo raio, na tocha do fim da passarela de madeira.", 141),
                 ("Ruby (Pear)", "Embaixo da escadaria de saída.", 142),
                 ("Blue Enigma", "Do Giant Majini que aparece com o Sky Emblem.", 143),
                 ("Topaz (Square)", "No outro corredor do raio, na tocha do segundo recuo.", 144),
                 ("Blue Enigma", "Do Giant Majini do lado sudoeste.", 145),
                 ("Ruby (Pear)", "Primeira sala dos espelhos, no chão da plataforma leste.", 148),
                 ("Idol (Gold)", "No pedestal da sala que abre com o terceiro espelho.", 150),
                 ("Ruby (Pear)", "Mesma sala, na caveira da direita.", 151),
                 ("Emerald (Pear)", "Mesma sala, na caveira da esquerda.", 152)]),

    parada("c5-1", F1, "5-1 Underground Garden", "1 emblema, 1 tesouro, AK-74 e o troféu dos Licker.",
           capitulo="5-1",
           avisos=[
               ("perdivel", "O emblema fica na primeira caverna, embaixo da ponte pequena. Pegue antes de entrar no túnel do norte."),
           ],
           trechos=[
               ("Underground Garden", [
                   E(23),
               ]),
               ("Progenitor Virus House", [
                   X("heart-stopper"),
                   T("lion-heart"),
                   A("ak-74"),
                   X("cap-5-1"),
               ]),
           ],
           ouro=[("Ruby (Square)", "Logo no começo: suba a escada, vire para trás e olhe a fenda no alto.", 155),
                 ("Jewel Beetle", "Nas pedras perto do cano que vaza.", 157),
                 ("Emerald (Pear)", "No alto da pedra, perto da luz do dia, antes de sair da caverna.", 158),
                 ("Barras de ouro", "No cofre da Monitor Room.", 161),
                 ("2 Lion Heart", "Da sala onde os Licker não ouvem quem anda devagar.", 162),
                 ("Lion Heart", "Dos Licker que vêm quando você chama o elevador.", 164)]),

    parada("c5-2", F1, "5-2 Experimental Facility", "1 emblema, 2 tesouros e a SIG 556.",
           capitulo="5-2",
           avisos=[
               ("perdivel", "Dead Bride's Necklace vem dos corpos da esteira. Não atravesse correndo: fique no meio até achar um com o colar. Se não vier nenhum, o 6-1 tem três que caem com certeza."),
           ],
           trechos=[
               ("Missile Area", [
                   E(24),
                   A("sig-556"),
                   T("power-stone"),
                   T("dead-brides-necklace"),
                   X("cap-5-2"),
               ]),
           ],
           ouro=[("Lion Heart", "Dos Licker dos corredores do começo. Dá para tirar uns três.", 165)]),

    parada("c5-3", F1, "5-3 Uroboros Research Facility", "O maior de todos: 3 emblemas, 10 tesouros, PSG-1, L. Hawk e dois troféus de chefe.",
           capitulo="5-3",
           avisos=[
               ("perdivel", "Heart of Africa só aparece se você machucar o Wesker antes dos 7 minutos. Com ele aparecido, pegue ANTES de arrancar o aparelho da Jill: a cena termina o capítulo."),
               ("perdivel", "Na luta do Wesker há quatro tesouros e a L. Hawk. Pegue na ordem da lista, com calma: o relógio de 7 minutos só importa para o Heart of Africa."),
               ("perdivel", "Emerald (Brilliant) e Sapphire (Oval) vêm de vasos e podem não vir. Quebre o vaso ANTES de qualquer outra coisa. Não veio? Volte ao último checkpoint e quebre de novo."),
               ("perdivel", "O emblema do elevador redondo fica na plataforma de onde descem inimigos. Atire de baixo ANTES de ligar o elevador."),
               ("atencao", "Não mate a Jill. Se ela morrer é Game Over. Use pistola, mire só no aparelho do peito e arranque com ela EM PÉ: no chão o troféu não sai."),
               ("dica", "Entre com um Rocket Launcher ALÉM do que você guarda para o Stockpile, ou com uma magnum. O 3-1 tem um, e dá para repetir."),
           ],
           trechos=[
               ("Uroboros Research Facility", [
                   E(25),
                   T("sapphire-marquise"),
               ]),
               ("Missile Area 2F", [
                   A("psg-1"),
                   T("royal-necklace"),
               ]),
               ("Elevador redondo", [
                   E(26),
               ]),
               ("Monarch Room Entrance: as obras", [
                   T("ruby-brilliant"),
                   E(27),
                   T("chalice-gold"),
                   T("topaz-brilliant"),
               ]),
               ("Monarch Room: Wesker e Jill", [
                   T("emerald-brilliant"),
                   T("sapphire-oval"),
                   T("sapphire-brilliant"), T("emerald-oval"), A("l-hawk"),
                   X("bad-blood"),
                   T("heart-of-africa"),
                   X("masters-of-removing"),
                   X("cap-5-3"),
               ]),
           ],
           ouro=[("Power Stone", "Dos Reaper da passarela dos casulos.", 172),
                 ("Jewel Bangle", "Do Big Man que vem depois da alavanca.", 174),
                 ("Lion Heart", "Dos Licker da passarela das obras.", 180)]),

    parada("c6-1", F1, "6-1 Ship Deck", "Os 3 últimos emblemas, o Topaz (Oval) e a Jail Breaker.",
           capitulo="6-1",
           avisos=[
               ("perdivel", "Topaz (Oval): do alto da primeira torre, mate com o rifle o Majini da passarela ANTES de entrar na gaiola. Depois da gaiola ele não solta mais nada."),
               ("perdivel", "Do mesmo lugar, acerte o emblema da torre do radar."),
               ("atencao", "Não mate o operador que fica dentro da cabine do guindaste. Uma fonte diz que isso tira os outros Topaz (Oval) do convés."),
               ("perdivel", "O segundo emblema fica dentro de um contêiner. Guarde uma Hand Grenade para ele, além da do Stockpile."),
           ],
           trechos=[
               ("Observation Platform", [
                   E(28),
                   P("passarela", "Mire na passarela do guindaste e mate o Majini de lá. Se quiser os extras, mate também os que estão em cima do braço do guindaste."),
               ]),
               ("Side Deck", [
                   X("the-works"),
               ]),
               ("Cargo Area", [
                   E(29),
                   T("topaz-oval"),
               ]),
               ("Ship Hold", [
                   A("jail-breaker"),
                   E(30),
                   X("badge-of-honor"),
                   X("cap-6-1"),
               ]),
           ],
           ouro=[("Jewel Bangle", "Do Big Man do Side Deck.", 195),
                 ("Topaz (Oval)", "No chão, perto da Sheva, se você matou os do braço do guindaste.", 199),
                 ("Barras de ouro", "No cofre do contêiner mais ao leste.", 200),
                 ("2 Jewel Bangle", "Dos dois Big Man da emboscada, na volta.", 201),
                 ("Topaz (Oval)", "No chão, perto dos dois Big Man.", 203),
                 ("Barras de ouro", "No cofre atrás do elevador de carga, na outra área.", 204),
                 ("3 Dead Bride's Necklace", "Dos três Majini de lança-foguetes do fim.", 207)]),

    parada("c6-2", F1, "6-2 Main Deck", "Sem coletável novo. Só dois Chalice (Gold) repetidos, pelo ouro.",
           capitulo="6-2",
           trechos=[
               ("Fim do capítulo", [
                   X("cap-6-2"),
               ]),
           ],
           ouro=[("Chalice (Gold)", "Records Room, sala à direita depois da fuga, no armário.", 210),
                 ("Chalice (Gold)", "Meeting Room, no andar de cima, no armário do meio.", 211)]),

    parada("c6-3", F1, "6-3 Bridge Deck", "O último tesouro, e só o Chris alcança. Fim do Veteran.",
           capitulo="6-3",
           avisos=[
               ("perdivel", "Diamond (Marquise): no vulcão, atire na pedra de cor diferente ANTES de cruzar a ponte que desaba. Ela cai e vira degrau. Sem isso não dá para chegar."),
               ("atencao", "Tem de estar jogando com o CHRIS. Com a Sheva o tesouro é inalcançável."),
               ("atencao", "Está com um tesouro faltando? O troféu aparece com o último, ou ao sair para o Item Management. Não desligue o jogo na hora."),
           ],
           trechos=[
               ("Volcano", [
                   P("pedra", "Assim que a luta começar, vire para o lado contrário do Wesker e corra, mas PARE antes da ponte. Atire na base da pedra grande à frente até ela cair."),
                   P("descer", "Agora cruze. A ponte desaba e você cai no nível de baixo. Vire à esquerda e pule pela pedra que caiu."),
                   T("diamond-marquise"),
                   X("museum"),
                   *V("trofeu", "cap-6-3", "recruit", "soldier", "veteran"),
               ]),
           ],
           ouro=[("2 Dead Bride's Necklace", "Dos dois Majini de lança-foguetes antes das alavancas.", 212),
                 ("2 Power Stone", "Dos dois Reaper que saem quando vocês puxam as alavancas.", 214)]),
]
