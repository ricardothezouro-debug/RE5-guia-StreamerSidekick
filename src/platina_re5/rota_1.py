"""Rota: preparo e capítulos 1-1 a 3-3, na primeira vez."""

from __future__ import annotations

from .rota_base import A, E, O, P, T, V, X, parada

F0 = "Antes de começar"
F1 = "Primeira vez: Veteran, com todos os coletáveis"

PARADAS = [
    parada("preparo", F0, "Antes de apertar New Game",
           "O que vale para o jogo inteiro. Dois minutos aqui evitam repetir capítulo.",
           avisos=[
               ("dica", "Nenhum troféu se perde de vez: todo capítulo pode ser repetido pelo Chapter Select, e armas, ouro, emblemas e tesouros continuam com você. PERDÍVEL NESTA VISITA quer dizer que, se passar, só repetindo o capítulo."),
               ("atencao", "Termine o capítulo depois de pegar um emblema. Uma fonte diz que ele fica salvo mesmo saindo no meio, mas é uma só: não conte com isso."),
               ("atencao", "Com outra pessoa no controle, comece cada capítulo do início. Entrar pelo Continue pode não contar o capítulo como terminado."),
           ],
           trechos=[("Configurar", [
               P("veteran", "Comece sozinho, offline, no Veteran. Terminar nele já dá Recruit e Soldier junto, e libera o Professional."),
               P("guardar", "Regra do jogo inteiro: não venda arma nenhuma, e guarde pelo menos uma Hand Grenade, uma Incendiary Grenade, uma Flash Grenade, uma Proximity Bomb e um Rocket Launcher. O troféu Stockpile pede tudo ao mesmo tempo."),
               P("ovos", "Regra dos ovos: não use nem venda o primeiro de cada tipo. Egg Hunt pede os quatro juntos."),
               P("confianca", "Sempre que a Sheva curar você ou der um item, aperte círculo para agradecer. Isso já vai somando para Who Do You Trust?."),
           ])]),

    parada("c1-1", F1, "1-1 Civilian Checkpoint", "2 tesouros, 4 armas e 2 troféus de combate. Nenhum emblema.",
           capitulo="1-1",
           avisos=[
               ("perdivel", "A VZ61 fica em uma maleta no canto nordeste da praça, perto do portão fechado. Pegue assim que o Executioner derrubar a grade: quando o helicóptero abre a porta e você sai, o capítulo acaba."),
               ("perdivel", "Topaz (Marquise) só cai se você matar a primeira horda INTEIRA antes de descer pelo buraco."),
               ("dica", "Guarde os galões de óleo e a maior parte das granadas. Os troféus de matar três de uma vez são muito mais fáceis no Amateur, e a rota manda voltar aqui depois."),
           ],
           trechos=[
               ("Back Alley East", [
                   A("m92f"),
               ]),
               ("Back Alley West", [
                   T("topaz-marquise"),
               ]),
               ("Public Assembly: a praça", [
                   X("a-cut-above"),
                   A("hand-grenade"),
                   A("vz61"),
                   A("incendiary-grenade"),
                   T("gold-ring"),
                   X("ride-the-lightning"),
                   X("cap-1-1"),
               ]),
           ]),

    parada("c1-2", F1, "1-2 Public Assembly", "3 emblemas, 2 tesouros e a Ithaca M37.",
           capitulo="1-2",
           avisos=[
               ("perdivel", "O primeiro emblema só dá para acertar da varanda, e o segundo só enquanto você sobe pelo prédio quebrado. Depois do elevador do fim, o capítulo acaba."),
           ],
           trechos=[
               ("Urban District", [
                   E(1),
                   T("antique-clock"),
                   A("ithaca"),
                   T("ivory-relief"),
               ]),
               ("Abandoned Building", [
                   E(2),
               ]),
               ("Furnace Facility", [
                   E(3),
                   X("cap-1-2"),
               ]),
           ],
           ouro=[("Gold Ring", "Cai do Uroboros, só se você matar com armas e botijões, sem a fornalha. Não vale o risco no Veteran.", 11)]),

    parada("c2-1", F1, "2-1 Storage Facility", "5 emblemas, 5 tesouros, MP5 e S75.",
           capitulo="2-1",
           avisos=[
               ("perdivel", "Há um emblema em cada área e não dá para voltar depois de passar de uma para a outra. Confira a lista antes do túnel de esgoto, de usar a Port Key, da porta vermelha do porto e do Assist Jump da Shanty Town."),
               ("perdivel", "Leve uma Hand Grenade ao porto: é ela que abre o caminho até o baú do Ruby (Marquise). Se gastou todas, procure uma nas bancas de fruta."),
           ],
           trechos=[
               ("Storage Facility", [
                   A("mp5"),
                   E(4),
               ]),
               ("The Bridge", [
                   T("jewel-bangle"),
                   X("fireworks"),
                   E(5),
               ]),
               ("The Port", [
                   T("sapphire-pear"),
                   P("fujao", "Antes de entrar no porto, fique à esquerda. Dê alguns passos até a Sheva dizer que tem alguém ali e mire de longe no Majini de camisa preta. Matando antes de ele fugir, cai um Diamond (Pear) extra."),
                   T("topaz-pear"),
                   E(6),
                   T("ruby-marquise"),
                   T("emerald-square"),
                   E(7),
                   A("s75"),
               ]),
               ("Shanty Town", [
                   E(8),
                   P("bau-final", "Abra o baú do beco antes da porta final."),
                   X("get-physical"),
                   X("cap-2-1"),
               ]),
           ],
           ouro=[("Diamond (Pear)", "Cai do Majini que foge, no porto.", 20),
                 ("Jewel Bangle", "Cai do Big Man que vem depois da Port Key. Se você matou o fujão, ele não solta nada.", 28),
                 ("Baú do fim", "No beco da saída. Vem ouro ou pedras, e o conteúdo muda.", 32)]),

    parada("c2-2", F1, "2-2 Train Station", "3 emblemas, 7 tesouros, Dragunov, Flash Grenade e mina.",
           capitulo="2-2",
           avisos=[
               ("perdivel", "O emblema da torre de energia fica logo na saída. Depois do trole e do elevador não tem volta."),
               ("perdivel", "Antes de empurrar o carrinho do fim e pular do penhasco, desça a escada do lado esquerdo do morro: o Diamond (Square) fica lá."),
               ("atencao", "Guarde uma Flash Grenade e uma Proximity Bomb deste capítulo. São as primeiras do jogo."),
           ],
           trechos=[
               ("Train Station", [
                   E(9),
                   T("jewel-beetle"),
               ]),
               ("The Mines", [
                   E(10),
                   T("ruby-pear"),
                   T("diamond-oval"),
                   A("flash-grenade"),
                   T("ruby-square"),
               ]),
               ("Mining Area", [
                   A("dragunov"),
                   X("be-the-knife"),
                   X("exploding-heads"),
                   T("diamond-brilliant"),
                   T("diamond-pear"),
                   E(11),
                   T("diamond-square"),
                   A("proximity-bomb"),
                   X("cap-2-2"),
               ]),
           ],
           ouro=[("Jewel Beetle", "Na primeira plataforma antes do teto do trem, à direita.", 35),
                 ("Ruby (Pear) invisível", "No teto do túnel, perto dos dois sacos de areia da esquerda. Mire para cima até a mira ficar vermelha.", 36),
                 ("Ruby (Pear)", "No alto, depois do primeiro trecho com água.", 37),
                 ("Ruby (Square)", "Na parede do túnel de saída, no alto, antes do elevador.", 43)]),

    parada("c2-3", F1, "2-3 Savanna", "Sem coletável. Um troféu de prata, no jipe.",
           capitulo="2-3",
           trechos=[
               ("No jipe", [
                   X("drive-by"),
                   X("cap-2-3"),
               ]),
           ]),

    parada("c3-1", F1, "3-1 Marshlands", "4 emblemas, 6 tesouros, 3 ovos, Rocket Launcher e S&W M29.",
           capitulo="3-1",
           avisos=[
               ("perdivel", "Depois de abrir o portão das quatro placas não dá para voltar às ilhas. Antes dele: 3 emblemas, 4 tesouros, o Rocket Launcher e os ovos."),
               ("perdivel", "O emblema da vila fica embaixo da plataforma de entrada. Vire para trás assim que pular na água."),
               ("dica", "O primeiro emblema pede um rifle: a S75 ou a Dragunov."),
               ("dica", "Não veio o ovo dourado? Não pare por causa dele. Dá para voltar só até a ilha das galinhas pelo Chapter Select, leva poucos minutos."),
           ],
           trechos=[
               ("South Dock: o cais do começo", [
                   T("beetle-brown"),
                   E(12),
               ]),
               ("Ilha do sudoeste", [
                   T("idol-silver"),
               ]),
               ("Ilha do nordeste", [
                   T("emerald-pear"),
               ]),
               ("Poultry Farm: a ilha do meio", [
                   E(13),
                   T("chalice-silver"),
                   O("white"), O("brown"), O("gold"),
               ]),
               ("Navio e fazenda de peixe", [
                   A("rocket-launcher"),
                   E(14),
               ]),
               ("A vila", [
                   E(15),
                   A("m29"),
                   X("lead-aspirin"),
                   T("blue-enigma"),
                   T("ceremonial-mask"),
                   X("cap-3-1"),
               ]),
           ],
           ouro=[("Ruby (Pear)", "No cais do começo, na caveira à esquerda.", 50),
                 ("Beetle (Brown)", "Na árvore ao norte do cais do sudoeste. De barco, a Sheva pega.", 57),
                 ("Beetle (Brown)", "Em uma árvore na cerca, de barco, em frente ao cais do nordeste.", 59),
                 ("Beetle (Brown)", "Na árvore do nordeste da área dos crocodilos.", 60),
                 ("Ruby (Pear)", "No poste da direita da estrutura, na área dos crocodilos.", 61),
                 ("Ruby (Pear)", "Ilha do nordeste, na caveira da cabana do leste.", 64),
                 ("Idol (Silver)", "Ilha do nordeste, no baú da torre. Peça para a Sheva no mesmo Assist Jump.", 66),
                 ("Beetle (Brown)", "No pilar de pedra da ilha das galinhas.", 71),
                 ("Beetle (Brown)", "No navio, na parte alagada do convés.", 73),
                 ("Beetle (Brown)", "Fazenda de peixe, na corda perto da água.", 76),
                 ("Chalice (Silver)", "Fazenda de peixe, no baú no alto da escada.", 77),
                 ("Jewel Beetle", "Vila, à direita da porta gradeada, perto da manivela.", 84)]),

    parada("c3-2", F1, "3-2 Execution Ground", "2 emblemas, um deles com relógio correndo, e 2 tesouros.",
           capitulo="3-2",
           avisos=[
               ("perdivel", "O segundo emblema fica ao lado de onde a contagem de 2 minutos COMEÇA, não perto do barco. Assim que ela começar, vire para trás e entre na casinha da direita, de porta vermelha. Só depois corra."),
           ],
           trechos=[
               ("Rio e túnel", [
                   T("sapphire-square"),
               ]),
               ("Tricell Camp", [
                   E(16),
               ]),
               ("Refinaria", [
                   T("venom-fang"),
               ]),
               ("Cais: 2 minutos", [
                   E(17),
                   X("cap-3-2"),
               ]),
           ],
           ouro=[("Ruby (Pear)", "Na primeira lanterna do túnel.", 87),
                 ("Jewel Beetle", "Acampamento, no barril da poça de óleo.", 89),
                 ("Pedra do penhasco", "Na parede de pedra, antes da refinaria.", 92),
                 ("Venom Fang", "Do segundo Chainsaw Majini, na outra válvula.", 94),
                 ("Jewel Beetle", "Atrás do pilar da válvula do meio.", 95),
                 ("2 Jewel Bangle", "Dos dois Big Man da defesa do 1F.", 96),
                 ("Gold Ring", "Do Chainsaw Majini da defesa do 2F.", 97),
                 ("Maleta com 3.000 de ouro", "No fim do píer, do lado oposto, assim que a contagem começa.", 98),
                 ("Gold Ring", "Do Big Man com cães, na contagem.", 100)]),

    parada("c3-3", F1, "3-3 Oil Field", "1 emblema, 1 tesouro e a M3.",
           capitulo="3-3",
           avisos=[
               ("perdivel", "O emblema fica embaixo da passarela do primeiro portão. Quando o barco parar, vire para trás e mire para cima."),
           ],
           trechos=[
               ("Primeiro portão", [
                   E(18),
               ]),
               ("Segundo portão", [
                   A("m3"),
                   T("emerald-marquise"),
                   X("cap-3-3"),
               ]),
           ],
           ouro=[("Sapphire (Pear)", "Passarela leste, no chão, perto da cabine de metal. Pule do lado da M3.", 103)]),
]
