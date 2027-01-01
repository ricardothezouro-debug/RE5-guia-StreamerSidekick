# Resident Evil 5: Platina

Guia de platina em português para o [Streamer Sidekick](https://github.com/ricardothezouro-debug). Feito para a versão de PS4.

## O que tem

- **Rota:** 24 paradas. Os 16 capítulos no Veteran, cada um com os troféus que valem a pena ali, emblemas, tesouros e armas, na ordem em que você passa por eles. Depois armas, rank S, figuras e roupas. Por fim, os 16 capítulos no Professional. Não há passo a passo de como avançar na fase.
- **Fotos:** os 30 emblemas, 49 dos 50 tesouros e 14 armas têm foto. O Sapphire (Trilliant), a M92F, as granadas e a mina têm mapa com o lugar marcado. O que só existe na loja não tem imagem.
- **Só pelo ouro:** os tesouros repetidos ficam no fim de cada capítulo, com foto e sem caixa, porque o troféu pede um de cada.
- **Emblemas, Tesouros, Armas, Figuras e roupas, Rank S:** as mesmas caixas da rota em listas. Marcar em um lugar marca no outro.
- **O que se perde:** tudo que some na visita, capítulo por capítulo, e o que não se perde.
- **Troféus:** os 51, com dica e filtro.
- **Mais fácil:** outro caminho, separado da rota principal.

O aviso `PERDÍVEL` aparece sempre, mesmo com o capítulo fechado. As fontes de cada afirmação que pode custar horas estão em [SOURCES.md](SOURCES.md).

## Rodar sozinho

```bash
pip install -r requirements.txt
cd src && python -m platina_re5
```

Se as fotos não carregarem fora do Sidekick, instale também o `certifi`.

## Testes

```bash
T=$(mktemp -d) && HOME="$T" APPDATA="$T" LOCALAPPDATA="$T" QT_QPA_PLATFORM=offscreen python -m pytest -q
```

Os testes usam uma pasta temporária e nunca tocam o progresso real.

## Créditos

Fotos de Eerie Goes D, do [guia visual na Steam](https://steamcommunity.com/sharedfiles/filedetails/?id=3155483377), e mapas do [Evil Resource](https://www.evilresource.com/resident-evil-5). São abertos pelo link original e guardados só no computador de quem usa. As fotos são da versão de PC. Resident Evil é da Capcom. Projeto de fã, sem ligação com a empresa.
