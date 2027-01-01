"""Travas de conteúdo: contagem, id único, ordem, referência válida, foto e aviso de perdível."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import pytest

from platina_re5 import (arma_data, emblema_data, extra_data, fotos, guide_data, progress, rota, rota_base,
                         srank_data, tesouro_data, trofeu_data)

RAIZ = Path(__file__).resolve().parents[1]
PACOTE = RAIZ / "src" / "platina_re5"
CAPITULOS = list(trofeu_data.CAPITULOS)
PRIMEIRA_VEZ = [p for p in rota.PARADAS if p["id"].startswith("c") and p["capitulo"]]


@pytest.mark.parametrize("tipo,total", [
    ("emblema", 30), ("tesouro", 50), ("arma", 27), ("max", 18), ("ovo", 4), ("figura", 46), ("roupa", 8),
    ("srank", 16), ("pro", 16), ("trofeu", 51)])
def test_totais_do_jogo(tipo, total):
    chaves = progress.chaves_por_tipo()[tipo]
    assert len(chaves) == len(set(chaves)) == total


def test_so_a_rota_ja_leva_a_tudo():
    """Cada caixa do guia mora em uma parada, e em uma só."""
    na_rota = Counter(c for p in rota.PARADAS for c in progress.chaves_da_parada(p))
    assert [c for c, n in na_rota.items() if n > 1] == []
    assert set(na_rota) == set(progress.todas())


def test_trofeus_por_tier():
    assert Counter(t[2] for t in trofeu_data.TROFEUS) == trofeu_data.TOTAIS == {
        "platina": 1, "ouro": 1, "prata": 11, "bronze": 38}


def test_os_16_capitulos_em_ordem_nas_duas_vezes():
    assert [p["capitulo"] for p in PRIMEIRA_VEZ] == CAPITULOS
    assert [i for t, i in rota_base.itens(rota.POR_ID["professional"]) if t == "pro"] == CAPITULOS
    for p in PRIMEIRA_VEZ:
        assert p["titulo"].startswith(p["capitulo"]) and f"cap-{p['capitulo']}" in [i for _t, i in rota_base.itens(p)]


def test_coletavel_na_parada_do_proprio_capitulo():
    donos = {("emblema", e[0]): e[1] for e in emblema_data.EMBLEMAS}
    donos.update({("tesouro", t[0]): t[2] for t in tesouro_data.TESOUROS})
    for (tipo, i), capitulo in donos.items():
        assert rota.POR_ID[rota.parada_de(tipo, i)]["capitulo"] == capitulo, i


def test_emblemas_numerados_na_ordem_da_rota():
    caminho = [i for p in rota.PARADAS for t, i in rota_base.itens(p) if t == "emblema"]
    assert caminho == [f"e{n}" for n in range(1, 31)]
    assert Counter(e[1] for e in emblema_data.EMBLEMAS) == {
        "1-2": 3, "2-1": 5, "2-2": 3, "3-1": 4, "3-2": 2, "3-3": 1, "4-1": 3, "4-2": 1,
        "5-1": 1, "5-2": 1, "5-3": 3, "6-1": 3}


def _posicao() -> dict[str, int]:
    return {c: n for n, c in enumerate(c for p in rota.PARADAS for c in progress.chaves_da_parada(p))}


def test_trofeu_vem_depois_do_que_ele_pede():
    onde, tipos = _posicao(), progress.chaves_por_tipo()
    for trofeu, pede in (("badge-of-honor", "emblema"), ("museum", "tesouro"), ("stockpile", "arma"),
                         ("take-it-to-the-max", "max"), ("action-figures", "figura"), ("all-dressed-up", "roupa"),
                         ("egg-hunt", "ovo"), ("war-hero", "pro"), ("platinum", "trofeu")):
        antes = [onde[c] for c in tipos[pede] if c != f"trofeu:{trofeu}"]
        assert max(antes) < onde[f"trofeu:{trofeu}"], trofeu


def test_arma_que_abre_outra_vem_antes():
    onde = _posicao()
    for base, nova in (("m92f", "m93r"), ("ithaca", "hydra"), ("m29", "m500"), ("vz61", "gatling"), ("s75", "longbow")):
        assert onde[f"arma:{base}"] < onde[f"max:{base}"] < onde[f"arma:{nova}"]
    for i in arma_data.MELHORAM:
        assert onde[f"arma:{i}"] < onde[f"max:{i}"], i
    for trofeu, arma in (("crowd-control", "gatling"), ("bulls-eye", "longbow"), ("cattle-prod", "stun-rod")):
        assert onde[f"arma:{arma}"] < onde[f"trofeu:{trofeu}"]
    assert onde["ovo:rotten"] < onde["trofeu:egg-on-your-face"]
    for figura in ("wesker-rare", "jill-rare"):
        assert max(onde[c] for c in progress.chaves_por_tipo()["srank"]) < onde[f"figura:{figura}"]


def test_ordem_que_ja_esteve_errada():
    """Cada linha saiu de uma conferência contra as fontes. Não inverter sem fonte nova."""
    onde = _posicao()
    for antes, depois in (
            ("emblema:e22", "tesouro:beetle-gold"), ("arma:vz61", "tesouro:gold-ring"),
            ("tesouro:diamond-square", "arma:proximity-bomb"), ("arma:proximity-bomb", "trofeu:cap-2-2"),
            ("passo:c6-1.passarela", "emblema:e29"), ("passo:c6-3.pedra", "passo:c6-3.descer"),
            ("passo:c6-3.descer", "tesouro:diamond-marquise"), ("trofeu:bad-blood", "tesouro:heart-of-africa"),
            ("tesouro:heart-of-africa", "trofeu:masters-of-removing"), ("tesouro:soul-gem", "trofeu:cap-4-1")):
        assert onde[antes] < onde[depois], (antes, depois)


def test_capitulo_sem_passo_a_passo():
    """Pedido de quem usa: nada de como avançar. Passo no capítulo, só o que faz um coletável sair."""
    passos = {f"{p['id']}.{i}" for p in PRIMEIRA_VEZ for t, i in rota_base.itens(p) if t == "passo"}
    assert passos == {"c2-1.fujao", "c2-1.bau-final", "c6-1.passarela", "c6-3.pedra", "c6-3.descer"}
    assert all(lista for p in rota.PARADAS for _nome, lista in p["trechos"]), "trecho vazio"


# Marcações da 1.0.0 que não podem mudar de nome: quem já instalou perderia o progresso.
def test_marcacoes_da_1_0_0():
    chaves = "\n".join(sorted(c for c in progress.todas() if not c.startswith("passo:")))
    assert hashlib.sha256(chaves.encode()).hexdigest() == "1abef24217e3dae267fa385b8c625acef2e4f9be9d4f11af9c50dc4f80892942"


def test_contas():
    assert arma_data.CUSTO_TOTAL == 1_373_500
    pagas = sum("500 pontos" in f[2] for f in extra_data.FIGURAS)
    assert pagas == 44 and pagas * 500 == 22_000
    assert [m[0] for m in srank_data.METAS] == CAPITULOS


@pytest.mark.parametrize("parada,trecho", [
    ("c1-1", "horda INTEIRA"), ("c1-1", "VZ61"), ("c3-1", "portão das quatro placas"), ("c3-2", "2 minutos"),
    ("c4-1", "Soul Gem"), ("c4-1", "TRÊS baús"), ("c4-2", "DUAS salas"), ("c5-3", "Heart of Africa"), ("c5-3", "Emerald (Brilliant)"), ("c6-1", "ANTES de entrar na gaiola"),
    ("c6-3", "ANTES de cruzar a ponte")])
def test_perdivel_critico_tem_aviso(parada, trecho):
    avisos = [texto for tipo, texto in rota.POR_ID[parada]["avisos"] if tipo == "perdivel"]
    assert any(trecho in a for a in avisos)


def test_capitulo_com_emblema_tem_aviso():
    for p in PRIMEIRA_VEZ:
        if any(t == "emblema" for t, _i in rota_base.itens(p)):
            assert any(t == "perdivel" for t, _x in p["avisos"]), p["id"]


def test_ids():
    assert len(rota.POR_ID) == len(rota.PARADAS)
    for p in rota.PARADAS:
        assert re.fullmatch(r"[a-z0-9-]+", p["id"])
        for tipo, i in rota_base.itens(p):
            assert re.fullmatch(r"[a-z0-9-]+", i), i
        for tipo, _texto in p["avisos"]:
            assert tipo in rota_base.TIPOS_DE_AVISO
    assert set(trofeu_data.DICAS) <= {t[0] for t in trofeu_data.TROFEUS}


def test_fotos():
    """Todo coletável que se acha no caminho tem foto ou mapa. O que só existe na loja não tem."""
    so_na_loja = {"p8", "p226", "m93r", "hydra", "m500", "stun-rod", "gatling", "longbow"}
    assert all(fotos.fotos_de("emblema", e[0]) for e in emblema_data.EMBLEMAS)
    assert all(fotos.fotos_de("tesouro", t[0]) for t in tesouro_data.TESOUROS)
    assert {a[0] for a in arma_data.ARMAS if not fotos.fotos_de("arma", a[0])} == so_na_loja
    conhecidas = {(c.split(":", 1)[0], c.split(":", 1)[1]) for c in progress.todas()}
    assert set(fotos.FOTO) | set(fotos.MAPA) <= conhecidas
    dos_itens = [n for lista in fotos.FOTO.values() for n, _l in lista]
    do_ouro = [foto for p in rota.PARADAS for _n, _o, foto in p["ouro"]]
    for numeros in (dos_itens, do_ouro):
        assert len(numeros) == len({fotos.ARQUIVO[n] for n in numeros}), "foto repetida"
    usadas = dos_itens + do_ouro
    assert set(usadas) == set(fotos.ARQUIVO), "endereço de foto sem uso"
    for p in rota.PARADAS:
        for nome, onde, foto in p["ouro"]:
            assert nome and onde and fotos.url_da_foto(foto).startswith("https://")


def _textos() -> list[Path]:
    return [p for p in PACOTE.glob("*.py") if p.name != "topbar.py"]


def test_abas_citadas_existem():
    nomes = {nome for _c, nome in guide_data.ABAS}
    for arquivo in _textos():
        for trecho in re.findall(r"\baba ([A-ZÀ-Ú][^\"]{0,20})", arquivo.read_text(encoding="utf-8")):
            assert any(trecho.startswith(n) for n in nomes), f"{arquivo.name}: aba {trecho}"


def test_sem_travessao_em_nada_que_se_le():
    for arquivo in [*_textos(), RAIZ / "README.md", RAIZ / "SOURCES.md", RAIZ / "platinas-entry.json"]:
        texto = arquivo.read_text(encoding="utf-8")
        assert "\u2014" not in texto and "\u2013" not in texto, arquivo.name


def test_sem_resto_de_outro_guia():
    for arquivo in [*PACOTE.glob("*.py"), RAIZ / "README.md", RAIZ / "pyproject.toml", RAIZ / "platinas-entry.json"]:
        assert not re.search(r"kh2|kingdom|critical mode|orichalcum", arquivo.read_text(encoding="utf-8"), re.I), arquivo.name


def test_so_pyside_e_biblioteca_padrao():
    livres = set(sys.stdlib_module_names) | {"PySide6", "streamer_sidekick", "certifi"}
    for arquivo in PACOTE.glob("*.py"):
        for modulo in re.findall(r"^\s*(?:from|import) ([A-Za-z_]\w*)", arquivo.read_text(encoding="utf-8"), re.M):
            assert modulo in livres, f"{arquivo.name}: {modulo}"


def test_entrada_do_catalogo():
    entrada = json.loads((RAIZ / "platinas-entry.json").read_text(encoding="utf-8"))
    assert entrada["id"] == guide_data.GUIDE_ID and entrada["accent"] == guide_data.ACCENT
    assert entrada["module"] == "platina_re5.module" and entrada["src_subdir"] == "src"
    assert f'version = "{entrada["version"]}"' in (RAIZ / "pyproject.toml").read_text(encoding="utf-8")


def test_importar_progresso():
    assert progress.limpar_importado({"emblema:e1": True, "emblema:e2": False, "xx": True}) == {"emblema:e1"}
    assert progress.limpar_importado(["emblema:e1", 3, "nada"]) == {"emblema:e1"}
    assert progress.limpar_importado("emblema:e1") == set()
