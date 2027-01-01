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
               P("sheva", "Não gaste munição boa com a Sheva. Deixe com ela uma arma comum e ervas, e pegue você os tesouros: os dois inventários contam."),
               P("confianca", "Sempre que a Sheva curar você ou der um item, aperte círculo para agradecer. Isso já vai somando para Who Do You Trust?."),
           ])]),

    parada("c1-1", F1, "1-1 Civilian Checkpoint", "2 tesouros, 4 armas e 2 troféus de combate. Nenhum emblema.",
           capitulo="1-1",
           avisos=[
               ("perdivel", "A VZ61 fica em uma maleta perto do portão fechado. Pegue assim que o Executioner derrubar a grade: quando o helicóptero abre a porta e você sai, o capítulo acaba."),
               ("perdivel", "Topaz (Marquise) só cai se você matar a primeira horda INTEIRA antes de descer pelo buraco."),
               ("dica", "Guarde os galões de óleo e a maior parte das granadas. Os troféus de matar três de uma vez são muito mais fáceis no Amateur, e a rota manda voltar aqui depois."),
           ],
           trechos=[
               ("Back Alley East", [
                   P("acougue", "Siga para o norte até o açougue. Chame a Sheva para dentro e abra a maleta."),
                   A("m92f"),
                   P("janela", "Passe pela oficina de móveis e pule a janela."),
               ]),
               ("Back Alley West", [
                   P("horda", "A horda vem pelos dois lados. Recue até o galpão e use a porta como gargalo. Mate todos, até não vir mais ninguém."),
                   T("topaz-marquise"),
                   P("buraco", "No Slaughterhouse, pegue a Hand Grenade da estante. Desça pelo buraco, atravesse o túnel e suba a escada até a casa da praça."),
               ]),
               ("Public Assembly: a praça", [
                   P("grade", "Depois da cena, fique dentro da casa. Empurre os móveis para a porta e as janelas."),
                   X("a-cut-above"),
                   P("subir", "Suba ao 3F da casa e pegue as granadas do chão. Sobreviva cerca de 1 minuto e meio até o portão cair."),
                   A("hand-grenade"),
                   P("grade-cai", "O Executioner derruba a grade e a praça se abre. Ainda não lute: corra até a maleta do canto nordeste."),
                   A("vz61"),
                   P("storehouse", "No Storehouse 2, a casa pequena da praça, abra o armário do lado oeste."),
                   A("incendiary-grenade"),
                   P("executioner", "Executioner: corra dele e atire nos pregos das costas. Granada faz ele ajoelhar. Barril e transformador tiram muita vida. Ele precisa cair antes do resgate."),
                   T("gold-ring"),
                   X("ride-the-lightning"),
                   P("resgate", "Aguente cerca de 4 minutos no total. O helicóptero abre a porta do fundo: saia por ela."),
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
                   P("portas", "Porta vermelha, porta azul e siga pela rua. Um Majini pula de trás das caixas em uma barraca."),
                   P("chave", "Na segunda escada vermelha quebrada, use o Assist Jump para a Sheva buscar a chave da casa abandonada. Espere embaixo, de costas para o beco, até ela descer."),
                   P("casa-sul", "Entre na casa de porta azul, sob a escada à direita. Suba ao 2F, pegue o First Aid Spray e vá para a varanda."),
                   E(1),
                   T("antique-clock"),
                   P("old-building", "Abra a casa de porta trancada com a chave."),
                   A("ithaca"),
                   P("mulher", "Na casa principal, a mulher vira Cephalo. Atire na cabeça e depois no bicho que sai dela."),
                   T("ivory-relief"),
               ]),
               ("Abandoned Building", [
                   P("predio", "Porta vermelha e suba o prédio quebrado. Pare perto do topo da escada e olhe para cima."),
                   E(2),
               ]),
               ("Furnace Facility", [
                   P("fornalha", "Pegue a Furnace Key. O Uroboros aparece. Derrube um botijão, atraia ele, exploda e, com ele parado dentro da fornalha, puxe a alavanca. Pode precisar de duas queimas."),
                   P("corredor", "Não chame o elevador ainda: olhe pela grade do corredor."),
                   E(3),
                   X("cap-1-2"),
               ]),
           ],
           chefes=[("Uroboros", "Tiro comum quase não machuca. Use os botijões da sala para atordoar, e a fornalha para queimar. Saia da sala antes de ligar.")],
           ouro=[("Gold Ring", "Cai do Uroboros, só se você matar com armas e botijões, sem a fornalha. Não vale o risco no Veteran.", 11)]),

    parada("c2-1", F1, "2-1 Storage Facility", "5 emblemas, 5 tesouros, MP5 e S75.",
           capitulo="2-1",
           avisos=[
               ("perdivel", "Há um emblema em cada área e não dá para voltar depois de passar de uma para a outra. Confira antes do túnel de esgoto, de usar a Port Key, da porta vermelha do porto e do Assist Jump da Shanty Town."),
               ("perdivel", "Leve uma Hand Grenade ao porto: é ela que abre o caminho até o baú do Ruby (Marquise). Se gastou todas, procure uma nas bancas de fruta."),
           ],
           trechos=[
               ("Storage Facility", [
                   A("mp5"),
                   E(4),
                   P("armadilha", "No caminho tem fio de explosivo: atire de longe ou desarme. Mate os cães (Adjule) e suba pelos contêineres."),
               ]),
               ("The Bridge", [
                   P("big-man", "No quintal, mate o Big Man Majini."),
                   T("jewel-bangle"),
                   X("fireworks"),
                   P("caminhao", "Na ponte vem um caminhão. Atire no motorista ou no barril, ou jogue uma Flash Grenade. Depois limpe a ponte."),
                   E(5),
                   P("esgoto", "Entre no túnel de esgoto, suba a escada."),
               ]),
               ("The Port", [
                   T("sapphire-pear"),
                   P("fujao", "Antes de entrar no porto, fique à esquerda. Dê alguns passos até a Sheva dizer que tem alguém ali e mire de longe no Majini de camisa preta. Matando antes de ele fugir, cai um Diamond (Pear) extra."),
                   T("topaz-pear"),
                   E(6),
                   T("ruby-marquise"),
                   T("emerald-square"),
                   P("chave-porto", "A Port Key fica pendurada dentro da casa de porta verde, no meio do porto. Quebre o cadeado ou entre pela janela de trás e atire na chave. Pegar dispara a emboscada: lute de um canto, com as costas na parede."),
                   P("helicoptero", "Use a Port Key no portão do fundo, perto dos barcos. Suba a escada da direita e espere o helicóptero limpar a área."),
                   E(7),
                   P("galpao-s75", "Entre no galpão de portão vermelho, no lado leste."),
                   A("s75"),
               ]),
               ("Shanty Town", [
                   P("casas", "Porta vermelha. Atravesse as casas até o 3F da casa do sul."),
                   E(8),
                   P("sheva-pulo", "Agora sim, o Assist Jump da Sheva. Cubra ela de longe com o rifle."),
                   P("chainsaw", "Chainsaw Majini: corra, use a escopeta na cabeça e não chegue perto. Ele solta a Guard Key."),
                   P("bau-final", "Abra o baú do beco antes da porta final."),
                   X("get-physical"),
                   X("cap-2-1"),
               ]),
           ],
           chefes=[("Chainsaw Majini", "Um golpe dele mata na hora. Tiro de escopeta na cabeça atordoa. Ele pode levantar depois de cair: espere de longe e acerte de novo. Tem um transformador em cima do pé da escada.")],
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
                   P("caes", "Cuidado com os fios de explosivo e os cães na virada das madeiras. Do alto da pilha os arqueiros não acertam você."),
                   T("jewel-beetle"),
                   P("trole", "Ande pelo teto dos trens, pegue o trole e desça no elevador."),
               ]),
               ("The Mines", [
                   P("lanterna", "Dê a lanterna para a Sheva e fique com a arma. Primeira bifurcação: esquerda. Segunda: a direita é beco sem saída, só com caixas e barris para saquear. Volte e siga pelo outro lado."),
                   P("ponte", "Na ponte, pare no meio e olhe para a direita."),
                   E(10),
                   T("ruby-pear"),
                   P("desvio", "Siga com a parede da esquerda até o desvio com barril, caixa e baú. Tem cobra dentro da caixa."),
                   T("diamond-oval"),
                   P("manivela", "No portão, gire a manivela e vire para trás: vem uma horda pelo túnel. Passe e encoste no nicho da esquerda para se defender."),
                   P("caveiras", "Na sala grande, entre no túnel pequeno do lado oeste do 1F e mexa na pilha de caveiras."),
                   A("flash-grenade"),
                   T("ruby-square"),
                   P("subida", "Suba até o 3F, limpe os arqueiros de cima e saia pelo elevador."),
               ]),
               ("Mining Area", [
                   P("escritorio", "Depois da cena com Irving, fique longe do armário: quem está na metralhadora atira em você ali."),
                   P("torreta", "Da janela, com a S75, mate primeiro quem está na metralhadora e quem aperta o detonador, no alto à frente."),
                   P("armario", "Agora abra o armário à esquerda, antes de sair."),
                   A("dragunov"),
                   X("be-the-knife"),
                   X("exploding-heads"),
                   T("diamond-brilliant"),
                   T("diamond-pear"),
                   E(11),
                   P("morro", "Suba o caminho do morro e pare na escada do lado esquerdo."),
                   T("diamond-square"),
                   P("carrinho", "Deixe um espaço livre para as minas e a granada na mão. Empurre o carrinho e pule do penhasco: a luta começa na hora."),
                   P("minas", "As minas ficam no barraco de metal do lado oeste, já com a luta começada. Derrube o Popokarimu com uma granada, entre, pegue as duas e guarde uma."),
                   A("proximity-bomb"),
                   P("popokarimu", "Vença o Popokarimu. Modo ATTACK para a Sheva: segure círculo e escolha."),
                   X("cap-2-2"),
               ]),
           ],
           chefes=[("Popokarimu", "O ponto fraco é a parte de dentro da cauda. Uma mina no chão derruba ele de barriga para cima. Fique de um lado e a Sheva do outro. Não lute perto do penhasco.")],
           ouro=[("Jewel Beetle", "Na primeira plataforma antes do teto do trem, à direita.", 35),
                 ("Ruby (Pear) invisível", "No teto do túnel, perto dos dois sacos de areia da esquerda. Mire para cima até a mira ficar vermelha.", 36),
                 ("Ruby (Pear)", "No alto, depois do primeiro trecho com água.", 37),
                 ("Ruby (Square)", "Na parede do túnel de saída, no alto, antes do elevador.", 43)]),

    parada("c2-3", F1, "2-3 Savanna", "Capítulo de metralhadora no jipe. Sem coletável, com um troféu de prata.",
           capitulo="2-3",
           avisos=[
               ("atencao", "Não deixe a metralhadora esquentar até o fim. Parada, ela não defende você."),
           ],
           trechos=[
               ("No jipe", [
                   P("motos", "Mate as motos em rajadas curtas. Aperte o botão que aparecer na tela sem pressa: um erro custa muita vida."),
                   P("caminhao", "Nos caminhões blindados, atire na chapa do lado até ela cair e depois no motorista. O segundo caminhão da direita é o mais fácil."),
                   X("drive-by"),
               ]),
               ("Ndesu", [
                   P("ndesu", "Vença o Ndesu no porto."),
                   X("cap-2-3"),
               ]),
           ],
           chefes=[("Ndesu", "Atire nos parasitas pequenos dos braços e ombros. Quando todos somem, sai um grande nas costas: descarregue nele. Fogo contínuo interrompe os ataques dele, menos o pisão e o braço, que pedem botão. Quando ele levantar a pedra, exploda o barril ao lado. Entre uma coisa e outra, limpe os Majini dos dois lados.")]),

    parada("c3-1", F1, "3-1 Marshlands", "4 emblemas, 6 tesouros, 3 ovos, Rocket Launcher e S&W M29. Uma volta só pelas ilhas.",
           capitulo="3-1",
           avisos=[
               ("perdivel", "Depois de abrir o portão das quatro placas não dá para voltar às ilhas. Antes dele: 3 emblemas, 4 tesouros, o Rocket Launcher e os ovos."),
               ("perdivel", "O emblema da vila fica embaixo da plataforma de entrada. Vire para trás assim que pular na água."),
               ("dica", "O primeiro emblema pede um rifle: a S75 ou a Dragunov."),
           ],
           trechos=[
               ("South Dock: o cais do começo", [
                   T("beetle-brown"),
                   P("placa-1", "Pegue a Beast Slate, a primeira das quatro placas."),
                   E(12),
               ]),
               ("Ilha do sudoeste", [
                   P("sudoeste", "De barco, a ilha do sudoeste primeiro. Ali está a Warrior Slate."),
                   T("idol-silver"),
                   P("armadilha-canal", "Na saída de barco, uma armadilha fecha o canal. Chegue perto da torre e mate o Majini de cima: o caminho abre."),
               ]),
               ("Ilha do leste: crocodilos", [
                   P("leste", "Na ilha do leste, ande pela água só quando o crocodilo estiver longe. Ali está a Raptor Slate."),
               ]),
               ("Ilha do nordeste", [
                   T("emerald-pear"),
                   P("nordeste", "Use o Assist Jump na torre para a Sheva pegar a Shaman Slate. Com isso são quatro."),
               ]),
               ("Poultry Farm: a ilha do meio", [
                   P("galinhas", "Do cais, mire por baixo da cabana com o rifle."),
                   E(13),
                   T("chalice-silver"),
                   O("white"), O("brown"), O("gold"),
                   P("ovo-repetir", "Não veio o dourado? Não pare por causa dele. Dá para voltar só até aqui pelo Chapter Select, leva poucos minutos."),
               ]),
               ("Navio e fazenda de peixe", [
                   A("rocket-launcher"),
                   E(14),
               ]),
               ("A vila", [
                   P("portao", "Encaixe as quatro placas no portão do oeste. Pule na água e vire para trás."),
                   E(15),
                   A("m29"),
                   X("lead-aspirin"),
                   P("gigantes", "Dois Giant Majini entram com a emboscada. Lute da passarela de cima, com escopeta ou rifle na cabeça."),
                   T("blue-enigma"),
                   P("manivela", "Gire a manivela da ponte e abra a porta do outro lado."),
                   T("ceremonial-mask"),
                   P("bondinho", "Pegue o bondinho."),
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
                   P("jangada", "Nas jangadas, olhe para a água e não pare: o crocodilo mata na hora."),
                   P("lanternas", "No túnel, atire nas duas lanternas penduradas. A que conta é a segunda."),
                   T("sapphire-square"),
               ]),
               ("Tricell Camp", [
                   E(16),
               ]),
               ("Refinaria", [
                   P("valvulas", "Gire as duas válvulas dos cantos. Em cada uma aparece um Chainsaw Majini."),
                   T("venom-fang"),
                   P("josh", "Defenda o Josh enquanto ele abre as portas, no 1F e depois no 2F. Cuide das janelas do norte."),
               ]),
               ("Cais: 2 minutos", [
                   P("contagem", "O Irving foge e a contagem começa. NÃO corra ainda: vire para trás. A casinha de porta vermelha à direita, junto do píer, é o Storeroom C. Entre e olhe a parede da direita."),
                   E(17),
                   P("barco", "Agora corra para o outro lado do cais, até o barco, antes do zero."),
                   X("cap-3-2"),
               ]),
           ],
           chefes=[("Chainsaw Majini", "Um de cada vez, com escopeta na cabeça. Na refinaria dá para pular de plataforma e ganhar distância.")],
           ouro=[("Ruby (Pear)", "Na primeira lanterna do túnel.", 87),
                 ("Jewel Beetle", "Acampamento, no barril da poça de óleo.", 89),
                 ("Pedra do penhasco", "Na parede de pedra, antes da refinaria.", 92),
                 ("Venom Fang", "Do segundo Chainsaw Majini, na outra válvula.", 94),
                 ("Jewel Beetle", "Atrás do pilar da válvula do meio.", 95),
                 ("2 Jewel Bangle", "Dos dois Big Man da defesa do 1F.", 96),
                 ("Gold Ring", "Do Chainsaw Majini da defesa do 2F.", 97),
                 ("Maleta com 3.000 de ouro", "No fim do píer, do lado oposto, assim que a contagem começa.", 98),
                 ("Gold Ring", "Do Big Man com cães, na contagem.", 100)]),

    parada("c3-3", F1, "3-3 Oil Field", "1 emblema, 1 tesouro, a M3 e o Irving.",
           capitulo="3-3",
           avisos=[
               ("perdivel", "O emblema fica embaixo da passarela do primeiro portão. Quando o barco parar, vire para trás e mire para cima."),
           ],
           trechos=[
               ("Primeiro portão", [
                   E(18),
                   P("portao-1", "Suba, abra o portão e volte para o barco."),
               ]),
               ("Segundo portão", [
                   P("torretas", "Dois Majini usam metralhadoras fixas: mate de longe com o rifle antes de andar."),
                   A("m3"),
                   T("emerald-marquise"),
                   P("alavancas", "Puxem as duas alavancas, uma cada um, e desçam para o barco."),
               ]),
               ("Irving", [
                   P("irving", "Vença o Irving no convés."),
                   X("cap-3-3"),
               ]),
           ],
           chefes=[("Irving", "Você fica na Gatling de trás e deixa a Sheva na outra. Quebre os 4 tentáculos, depois acerte a boca quando ela abrir. Não deixe a arma esquentar. Aqui a vida que conta é a sua, não a do barco: leve cura. Um Rocket Launcher no corpo dele encurta a luta, mas guarde um para o Stockpile.")],
           ouro=[("Sapphire (Pear)", "Passarela leste, no chão, perto da cabine de metal. Pule do lado da M3.", 103)]),
]
