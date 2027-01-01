"""O que se perde, o que não se perde e o que só existe em uma situação."""

from __future__ import annotations

VEREDITO = [
    "Nenhum dos 51 troféus se perde de vez. Todo capítulo pode ser jogado de novo pelo Chapter Select.",
    "Armas, ouro, emblemas e tesouros passam de uma partida para outra, em qualquer dificuldade.",
    "O que existe é coletável que se perde NAQUELA visita. O aviso custa a você um capítulo repetido, não o save.",
]
SO_EM_CERTA_SITUACAO = [
    ("Topaz (Marquise), 1-1", "Só cai se a primeira horda inteira morrer."),
    ("Soul Gem, 4-1", "Só cai do Popokarimu. O jogo deixa fugir dele."),
    ("Heart of Africa, 5-3", "Só aparece se o Wesker for embora por dano, antes dos 7 minutos."),
    ("Emerald (Brilliant) e Sapphire (Oval), 5-3", "Saem de vaso e podem não vir. Volte ao checkpoint e quebre de novo."),
    ("Topaz (Oval), 6-1", "O Majini da passarela só solta se morrer antes da gaiola da Cargo Area C."),
    ("Diamond (Marquise), 6-3", "Só com o Chris, e só se você atirar na pedra antes de cruzar a ponte."),
    ("Who Do You Trust?", "Jogue sozinho. Com outra pessoa no controle as fontes discordam."),
    ("Crowd Control e Bull's-eye", "A Gatling Gun é só do Chris e o Longbow é só da Sheva."),
    ("Hand Grenade, Flash, Incendiary e Proximity Bomb", "Não aparecem no mapa no Professional. Guarde as do Veteran."),
]
NAO_SE_PERDE = [
    ("Vender tesouro", "Pode vender à vontade. O troféu conta o que você já pegou."),
    ("Espaços vazios na tela de tesouros", "Quatro vazios no fim são normais. Confie no troféu."),
    ("Gastar Rocket Launcher", "O navio do 3-1 tem outro cada vez que você repete o capítulo, e a loja vende."),
    ("Munição infinita", "Não tira troféu nenhum."),
    ("Trocar de dificuldade", "Cada dificuldade guarda os próprios capítulos terminados. Professional conta à parte, na segunda vez."),
    ("DLC e Versus", "Os troféus deles ficam fora da platina."),
]
CUIDADOS = [
    "Arma vendida sai do Stockpile. O troféu quer as 27 juntas.",
    "Ovo usado sai do Egg Hunt. O troféu quer os quatro juntos.",
    "Pegou emblema? Termine o capítulo antes de sair. Só uma fonte garante que ele fica salvo no meio.",
    "No cooperativo, comece do início do capítulo. Entrar pelo Continue pode não contar.",
]
