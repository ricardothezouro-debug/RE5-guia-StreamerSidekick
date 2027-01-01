"""A página abre, monta tudo, marca nos dois lugares e avisa quando a foto falha."""

from __future__ import annotations

import json

import pytest
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QLabel

from platina_re5 import guide_data, image_loader, module, page, paths, progress, rota, storage


@pytest.fixture
def pagina(monkeypatch):
    app = QApplication.instance() or QApplication([])

    def sem_rede(self, url, ok, falha):
        falha("sem rede no teste")

    monkeypatch.setattr(image_loader.ImageLoader, "carregar", sem_rede)
    storage.save_progress(set())
    storage.save_ui({})
    p = page.GuidePage()
    p.resize(1100, 860)
    p.show()
    for _ in range(3):  # a aba é montada num ciclo e o Qt a mostra no seguinte
        app.processEvents()
    yield p
    p.encerrar()
    p.deleteLater()
    app.processEvents()


def _abrir_tudo(p):
    for i in range(len(guide_data.ABAS)):
        p.abrir_aba(i)
    for dobra in p.findChildren(page.Dobra):
        dobra.abrir()
    for dobra in p.findChildren(page.Dobra):  # dobra dentro de dobra
        dobra.abrir()
    QApplication.processEvents()


def test_pasta_de_dados_isolada():
    assert "re5-guia-testes-" in paths.guide_dir_label()


def test_toda_aba_e_toda_dobra_abrem(pagina):
    _abrir_tudo(pagina)
    assert set(progress.todas()) == set(pagina._caixas), "Toda chave tem caixa em algum lugar"


def test_coletavel_marca_nas_duas_abas(pagina):
    _abrir_tudo(pagina)
    tipos = progress.chaves_por_tipo()
    for tipo in ("emblema", "tesouro", "arma", "max", "figura", "roupa", "ovo", "srank", "trofeu"):
        for chave in tipos[tipo]:
            assert len(pagina._caixas[chave]) == 2, chave
    for chave in ("emblema:e12", "tesouro:soul-gem", "arma:vz61", "srank:1-1", "trofeu:museum"):
        caixas = pagina._caixas[chave]
        caixas[0].setChecked(True)
        assert all(c.isChecked() for c in caixas), chave
    gravado = json.loads((paths.guide_dir() / "progress.json").read_text(encoding="utf-8"))
    assert isinstance(gravado, list) and "emblema:e12" in gravado
    assert module.module_info().status == "1/51 troféus"
    pagina._caixas["arma:vz61"][1].setChecked(False)
    assert "arma:vz61" not in storage.load_progress()


def test_nenhum_texto_mostra_codigo(pagina):
    _abrir_tudo(pagina)
    for r in pagina.findChildren(QLabel):
        if "&#" in r.text() or "&amp;" in r.text() or "&quot;" in r.text():
            assert r.textFormat() == Qt.TextFormat.RichText, r.text()


def test_perdivel_visivel_com_tudo_fechado(pagina):
    for dados in rota.PARADAS:
        avisos = [x for t, x in dados["avisos"] if t == "perdivel"]
        cartao = pagina._paradas[dados["id"]]
        cartao.dobra.abrir(False)
        visiveis = [r.text() for r in cartao.quadro.findChildren(QLabel) if r.isVisibleTo(pagina)]
        assert sum("PERDÍVEL" in t for t in visiveis) == len(avisos), dados["id"]


def test_trecho_segue_a_ordem_da_rota(pagina):
    """O que se vê de cima para baixo é a ordem da rota, com passo e coletável misturados."""
    dados = rota.POR_ID["c3-1"]
    cartao = pagina._paradas["c3-1"]
    cartao.dobra.abrir()
    QApplication.processEvents()
    alturas = [pagina._caixas[c][0].mapTo(cartao.quadro, pagina._caixas[c][0].rect().topLeft()).y()
               for c in progress.chaves_da_parada(dados)]
    assert alturas == sorted(alturas) and len(set(alturas)) == len(alturas)


def test_continuar_abre_a_primeira_incompleta(pagina):
    pagina._trocar_tudo({c for p in rota.PARADAS[:2] for c in progress.chaves_da_parada(p)})
    assert pagina._parada_atual() == rota.PARADAS[2]["id"]
    pagina.continuar()
    assert pagina._paradas[rota.PARADAS[2]["id"]].dobra.aberta


def test_busca(pagina):
    pagina.busca.setText("soul gem")
    pagina._buscar()
    assert len(pagina._caixas["tesouro:soul-gem"]) == 1
    pagina.busca.setText("nada com esse nome")
    pagina._buscar()
    assert pagina._caixas["tesouro:soul-gem"] == []
    pagina.ir_para("c4-1")
    assert pagina._lista_rota.isVisibleTo(pagina) and not pagina._resultados.isVisibleTo(pagina)


def test_foto_que_falha_avisa(pagina):
    pagina.ir_para("c1-2")
    foto = pagina.findChildren(page.Foto)[0]
    assert foto.estado == "falhou" and "não carregou" in foto.text()


def test_progresso_da_1_0_0_continua(pagina):
    """Passo que saiu do guia não conta, e o resto das marcações fica como estava."""
    storage.save_progress({"emblema:e1", "pro:1-1", "passo:c1-1.acougue"})
    nova = page.GuidePage()
    assert nova._quantos(progress.todas()) == 2
    nova._trocar_tudo(nova._feitos | {"emblema:e2"})
    assert {"emblema:e1", "emblema:e2", "pro:1-1"} <= storage.load_progress()
    nova.encerrar()


def test_filtro_de_trofeu(pagina):
    pagina.abrir_aba([c for c, _n in guide_data.ABAS].index("trofeus"))
    pagina.filtro_trofeu.setCurrentIndex(pagina.filtro_trofeu.findData("Capítulos"))
    assert sum(not q.isHidden() for q, *_ in pagina._linhas_trofeu) == 16


def test_janela_estreita_nao_corta(pagina):
    pagina.resize(760, 700)
    pagina.ir_para("c2-1")
    pagina._paradas["c2-1"].dobra.abrir()
    for dobra in pagina._paradas["c2-1"].quadro.findChildren(page.Dobra):
        dobra.abrir()
    QApplication.processEvents()
    assert all(g._colunas == 1 for g in pagina._paradas["c2-1"].quadro.findChildren(page.Grade))
    rolagem = pagina.pilha.widget(0).findChild(page.QScrollArea, "PageScroll")
    assert rolagem.widget().width() <= rolagem.viewport().width()


def test_modulo():
    info = module.module_info()
    assert info.module_id == guide_data.GUIDE_ID and info.accent == guide_data.ACCENT
    assert "PERDÍVEL" in module.help_text()
    tela = module.build_page()
    tela.encerrar()
