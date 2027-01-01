"""A página do guia."""

from __future__ import annotations

import html
import json
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QFileDialog, QFrame, QGridLayout, QHBoxLayout, QLabel, QLineEdit, QMessageBox,
    QProgressBar, QPushButton, QScrollArea, QStackedWidget, QVBoxLayout, QWidget,
)

from . import (arma_data, emblema_data, extra_data, facil_data, guide_data, perde_data, progress, rota,
               srank_data, tesouro_data, trofeu_data)
from .cores import TIER, cor
from .fotos import fotos_de, url_da_foto
from .image_loader import ImageLoader
from .paths import guide_dir_label
from .rota_base import itens as itens_da_parada
from .storage import load_progress, load_ui, save_progress, save_ui
from .topbar import InfoCorner, TopBar
from .widgets import CaixaMarcar, Dobra, Foto, Grade, Lupa, etiqueta, painel, rotulo

EMBLEMA = {e[0]: e for e in emblema_data.EMBLEMAS}
TESOURO = {t[0]: t for t in tesouro_data.TESOUROS}
ARMA = {a[0]: a for a in arma_data.ARMAS}
FIGURA = {f[0]: f for f in extra_data.FIGURAS}
ROUPA = {r[0]: r for r in extra_data.ROUPAS}
OVO = {o[0]: o for o in extra_data.OVOS}
TROFEU = {t[0]: t for t in trofeu_data.TROFEUS}

# Etiqueta que diz o que é cada linha no meio do caminho: (texto, cor do tema)
SELO = {"emblema": ("EMBLEMA", "success"), "tesouro": ("TESOURO", "warning"), "arma": ("ARMA", "primary"),
        "ovo": ("OVO", "ink"), "trofeu": ("TROFÉU", "danger"), "max": ("MELHORAR", "primary"),
        "figura": ("FIGURA", "ink-muted"), "roupa": ("ROUPA", "ink-muted"), "srank": ("RANK S", "success"),
        "pro": ("PROFESSIONAL", "primary")}
AVISO = {"perdivel": ("PERDÍVEL NESTA VISITA", "warning"), "atencao": ("ATENÇÃO", "danger"),
         "pro": ("NO PROFESSIONAL", "primary"), "dica": ("DICA", "ink-muted"),
         "facil": ("MAIS FÁCIL", "success")}
MAX_RESULTADOS = 40


def esc(texto) -> str:
    return html.escape(str(texto or ""))


def sem_acento(texto: str) -> str:
    partes = unicodedata.normalize("NFD", texto)
    return "".join(c for c in partes if not unicodedata.combining(c)).lower()


def milhar(numero: int) -> str:
    return f"{numero:,}".replace(",", ".")


def descrever(tipo: str, id: str) -> tuple[str, list[str]]:
    """(nome, linhas) de qualquer item que a rota manda pegar."""
    if tipo == "emblema":
        _id, capitulo, area, onde = EMBLEMA[id]
        return f"BSAA Emblem {id[1:]} de 30", [f"{capitulo}, {area}", onde]
    if tipo == "tesouro":
        _id, nome, capitulo, area, onde = TESOURO[id]
        return nome, [f"{capitulo}, {area}", onde]
    if tipo == "arma":
        _id, nome, _tipo, onde, preco, _custo, abre = ARMA[id]
        linhas = [onde]
        if preco:
            linhas.append(f"Na loja: {milhar(preco)} de ouro.")
        if abre:
            linhas.append(f"Melhorada até o fim, abre: {abre}.")
        return nome, linhas
    if tipo == "max":
        _id, nome, _tipo, _onde, _preco, custo, abre = ARMA[id]
        return f"{nome} no máximo", [f"Cerca de {milhar(custo)} de ouro no total."] + ([f"Abre: {abre}."] if abre else [])
    if tipo == "ovo":
        return OVO[id][1], [OVO[id][2]]
    if tipo == "figura":
        return FIGURA[id][1], [FIGURA[id][2]]
    if tipo == "roupa":
        return ROUPA[id][1], [ROUPA[id][2]]
    if tipo == "srank":
        return f"Rank S no {id}", [f"Pede {srank_data.meta(id)}."]
    if tipo == "pro":
        return f"{id} terminado no Professional", []
    _id, nome, tier, _grupo, pede = TROFEU[id]
    return f"Troféu {nome}", [f"{tier.capitalize()}. {pede}", *trofeu_data.DICAS.get(id, ())]


class Parada:
    """Cartão de uma parada. Aviso de perdível fica visível mesmo fechado."""

    def __init__(self, pagina: "GuidePage", numero: int, dados: dict) -> None:
        # O tema do Sidekick só pinta QFrame puro com este nome, não subclasse.
        self.quadro, caixa = painel()
        self.dados = dados
        self.chaves = progress.chaves_da_parada(dados)
        caixa.setSpacing(6)
        self.dobra = Dobra(f"{numero}. {dados['titulo']}", lambda c: pagina._montar_parada(self, c))
        caixa.addWidget(self.dobra.botao)
        objetivo = rotulo(esc(dados["objetivo"]), "Muted")
        objetivo.setContentsMargins(26, 0, 0, 0)
        caixa.addWidget(objetivo)
        for tipo, texto in dados["avisos"]:
            if tipo == "perdivel":
                caixa.addWidget(pagina._aviso(tipo, texto))
        caixa.addWidget(self.dobra)


class GuidePage(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._feitos = load_progress()
        self._ui = load_ui()
        self._caixas: dict[str, list[CaixaMarcar]] = {}
        self._contas: list[tuple[QLabel, list[str]]] = []
        self._paradas: dict[str, Parada] = {}
        self._dobras_spoiler: list[Dobra] = []
        self._linhas_trofeu: list[tuple[QWidget, str, str, str]] = []
        self._montadas: set[int] = set()
        self._spoilers = bool(self._ui.get("spoilers", False))
        self.fotos = ImageLoader(self)

        fora = QVBoxLayout(self)
        fora.setContentsMargins(0, 0, 22, 0)
        fora.setSpacing(12)
        self._montar_topo()
        self.top = TopBar(self, title=self._titulo, header=self._cabecalho, progress=self._progresso,
                          nav=self._abas, bar=self.barra, pills=self._pilulas,
                          load_ui=lambda: self._ui, save_ui=self._guardar_ui)
        fora.addWidget(self.top.widget)
        self.pilha = QStackedWidget()
        for _aba in guide_data.ABAS:
            vazio = QWidget()
            QVBoxLayout(vazio).setContentsMargins(0, 0, 0, 0)
            self.pilha.addWidget(vazio)
        fora.addWidget(self.pilha, 1)
        fora.addWidget(InfoCorner(f"{guide_data.RODAPE} Progresso salvo em {guide_dir_label()}"))
        self.lupa = Lupa(self)
        self._atualizar()
        QTimer.singleShot(0, self, lambda: self.abrir_aba(self.pilha.currentIndex()))

    # ------------------------------------------------------------------ vida
    def encerrar(self) -> None:
        """O Sidekick chama antes de destruir a página."""
        self.fotos.encerrar()

    def closeEvent(self, evento) -> None:  # noqa: N802
        self.encerrar()
        super().closeEvent(evento)

    def _guardar_ui(self, prefs: dict) -> None:
        self._ui = dict(prefs)
        save_ui(self._ui)

    # ------------------------------------------------------------------ topo
    def _montar_topo(self) -> None:
        self._titulo = rotulo(guide_data.GAME_NAME, "PageTitle")

        self._cabecalho = QWidget()
        coluna = QVBoxLayout(self._cabecalho)
        coluna.setContentsMargins(0, 0, 0, 0)
        coluna.setSpacing(10)
        coluna.addWidget(rotulo(guide_data.INTRO, "Muted"))
        coluna.addWidget(rotulo("  ·  ".join(guide_data.HERO), "Muted"))
        linha = QHBoxLayout()
        linha.setSpacing(8)
        self.botao_spoiler = QPushButton()
        self.botao_spoiler.setObjectName("GhostButton")
        self.botao_spoiler.clicked.connect(self._virar_spoilers)
        linha.addWidget(self.botao_spoiler)
        for texto, nome, acao in (("Exportar progresso", "GhostButton", self._exportar),
                                  ("Importar progresso", "GhostButton", self._importar),
                                  ("Apagar marcações", "DangerButton", self._apagar)):
            botao = QPushButton(texto)
            botao.setObjectName(nome)
            botao.clicked.connect(acao)
            linha.addWidget(botao)
        linha.addStretch(1)
        coluna.addLayout(linha)
        self._texto_spoiler()

        self._progresso = QWidget()
        linha = QHBoxLayout(self._progresso)
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(8)
        self.barra = QProgressBar()
        self.barra.setTextVisible(False)
        self.barra.setStyleSheet(
            f"QProgressBar{{background:{cor('sunken')};border:1px solid {cor('hairline-strong')};"
            "border-radius:2px;min-height:14px;max-height:14px}"
            f"QProgressBar::chunk{{background:{cor('primary')}}}")
        linha.addWidget(self.barra, 1)
        self._pilulas = []
        for _ in range(4):
            pilula = rotulo("", "StatusPill", quebra=False)
            self._pilulas.append(pilula)
            linha.addWidget(pilula, 0)

        self._abas = QWidget()
        linha = QHBoxLayout(self._abas)
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(4)
        self._abas.setStyleSheet(
            f"QPushButton#AbaDoGuia{{background:transparent;border:0;border-bottom:2px solid {cor('hairline')};"
            f"border-radius:0;padding:8px 4px;color:{cor('ink-muted')};font-weight:600}}"
            f"QPushButton#AbaDoGuia:hover{{color:{cor('ink')};border-bottom-color:{cor('control-border')}}}"
            f"QPushButton#AbaDoGuia:focus{{color:{cor('ink')};border-bottom-color:{cor('control-border')}}}"
            f"QPushButton#AbaDoGuia:checked{{color:{cor('ink')};border-bottom-color:{cor('primary')}}}")
        self._botoes_aba: list[QPushButton] = []
        for i, (_chave, nome) in enumerate(guide_data.ABAS):
            botao = QPushButton(nome)
            botao.setObjectName("AbaDoGuia")
            botao.setCheckable(True)
            botao.setCursor(Qt.CursorShape.PointingHandCursor)
            botao.clicked.connect(lambda _=False, n=i: self.abrir_aba(n))
            linha.addWidget(botao, 1)
            self._botoes_aba.append(botao)

    def abrir_aba(self, indice: int) -> None:
        for i, botao in enumerate(self._botoes_aba):
            botao.setChecked(i == indice)
        self._montar_aba(indice)
        self.pilha.setCurrentIndex(indice)

    def _montar_aba(self, indice: int) -> None:
        if indice in self._montadas:
            return
        self._montadas.add(indice)
        miolo = QWidget()
        coluna = QVBoxLayout(miolo)
        coluna.setContentsMargins(0, 0, 12, 0)
        coluna.setSpacing(12)
        getattr(self, f"_aba_{guide_data.ABAS[indice][0]}")(coluna)
        coluna.addStretch(1)
        rolagem = QScrollArea()
        rolagem.setObjectName("PageScroll")
        rolagem.setWidgetResizable(True)
        rolagem.setFrameShape(QFrame.Shape.NoFrame)
        rolagem.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        rolagem.setWidget(miolo)
        self.pilha.widget(indice).layout().addWidget(rolagem)
        self._atualizar()

    # --------------------------------------------------------------- spoilers
    def _texto_spoiler(self) -> None:
        self.botao_spoiler.setText("Esconder spoilers" if self._spoilers else "Mostrar spoilers")

    def _virar_spoilers(self) -> None:
        self._spoilers = not self._spoilers
        self._texto_spoiler()
        self._guardar_ui({**self._ui, "spoilers": self._spoilers})
        for dobra in self._dobras_spoiler:
            dobra.abrir(self._spoilers)

    def _dobra_spoiler(self, titulo: str, montar) -> QWidget:
        """Dobra com a etiqueta SPOILER do lado. Perdível nunca passa por aqui."""
        dobra = Dobra(titulo, montar)
        dobra.botao.layout().insertWidget(1, etiqueta("SPOILER", "ink-faint"))
        self._dobras_spoiler.append(dobra)
        dobra.abrir(self._spoilers)
        return dobra

    # -------------------------------------------------------------- progresso
    def _caixa(self, chave: str, texto_html: str, nome: str) -> CaixaMarcar:
        caixa = CaixaMarcar(texto_html, nome)
        caixa.setChecked(chave in self._feitos)
        caixa.toggled.connect(lambda marcada, c=chave: self._marcar(c, marcada))
        self._caixas.setdefault(chave, []).append(caixa)
        return caixa

    def _marcar(self, chave: str, marcada: bool) -> None:
        self._feitos.add(chave) if marcada else self._feitos.discard(chave)
        self._espelhar(chave)
        if save_progress(self._feitos) is False:
            self._pilulas[0].setText("Não consegui salvar o progresso")
            return
        self._atualizar()

    def _espelhar(self, chave: str) -> None:
        for caixa in self._caixas.get(chave, []):
            caixa.blockSignals(True)
            caixa.setChecked(chave in self._feitos)
            caixa.blockSignals(False)

    def _quantos(self, chaves) -> int:
        return sum(c in self._feitos for c in chaves)

    def _contar(self, etiqueta_conta: QLabel, chaves: list[str]) -> None:
        self._contas.append((etiqueta_conta, list(chaves)))
        etiqueta_conta.setText(f"{self._quantos(chaves)}/{len(chaves)}")

    def _atualizar(self) -> None:
        todas = progress.todas()
        feitas = self._quantos(todas)
        self.barra.setRange(0, len(todas))
        self.barra.setValue(feitas)
        tipos = progress.chaves_por_tipo()
        textos = [f"{feitas}/{len(todas)} no total"]
        for tipo, nome in (("trofeu", "troféus"), ("emblema", "emblemas"), ("tesouro", "tesouros")):
            textos.append(f"{self._quantos(tipos[tipo])}/{len(tipos[tipo])} {nome}")
        for pilula, texto in zip(self._pilulas, textos):
            pilula.setText(texto)
        for conta, chaves in self._contas:
            feitas = self._quantos(chaves)
            conta.setText("completo" if chaves and feitas == len(chaves) else f"{feitas}/{len(chaves)}")
        if self._linhas_trofeu:
            self._filtrar_trofeus()
        if hasattr(self, "top"):
            self.top.sync()

    def _trocar_tudo(self, feitos: set[str]) -> None:
        self._feitos = set(feitos)
        for chave in self._caixas:
            self._espelhar(chave)
        save_progress(self._feitos)
        self._atualizar()

    def _exportar(self) -> None:
        destino, _ = QFileDialog.getSaveFileName(self, "Exportar progresso", "re5-platina-progresso.json",
                                                 "JSON (*.json)")
        if not destino:
            return
        dados = {"guide": guide_data.GUIDE_ID, "version": 1,
                 "exportedAt": datetime.now(timezone.utc).isoformat(), "done": sorted(self._feitos)}
        try:
            Path(destino).write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError as erro:
            QMessageBox.warning(self, "Exportar progresso", f"Não consegui salvar o arquivo: {erro}")

    def _importar(self) -> None:
        origem, _ = QFileDialog.getOpenFileName(self, "Importar progresso", "", "JSON (*.json)")
        if not origem:
            return
        try:
            dados = json.loads(Path(origem).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            QMessageBox.warning(self, "Importar progresso", "Não consegui ler esse arquivo.")
            return
        novos = progress.limpar_importado(dados.get("done", dados) if isinstance(dados, dict) else dados)
        if not novos:
            QMessageBox.warning(self, "Importar progresso",
                                "Esse arquivo não tem marcações deste guia. Nada mudou.")
            return
        self._trocar_tudo(novos)

    def _apagar(self) -> None:
        resposta = QMessageBox.question(self, "Apagar marcações",
                                        "Apagar todas as marcações deste guia? Não dá para desfazer.")
        if resposta == QMessageBox.StandardButton.Yes:
            self._trocar_tudo(set())

    # ----------------------------------------------------------- peças comuns
    def _aviso(self, tipo: str, texto: str) -> QWidget:
        nome, nome_da_cor = AVISO[tipo]
        lbl = rotulo(f"<span style='color:{cor(nome_da_cor)};font-weight:700'>{nome}</span>  {esc(texto)}")
        lbl.setContentsMargins(26, 2, 0, 2)
        return lbl

    def _pontos(self, coluna: QVBoxLayout, linhas, nome: str = "") -> None:
        for linha in linhas:
            coluna.addWidget(rotulo(f"• {esc(linha)}", nome))

    def _secao(self, coluna: QVBoxLayout, titulo: str, linhas=()) -> QVBoxLayout:
        quadro, caixa = painel()
        caixa.addWidget(rotulo(titulo, "SectionTitle"))
        self._pontos(caixa, linhas)
        coluna.addWidget(quadro)
        return caixa

    def _foto(self, url: str, legenda: str) -> Foto:
        foto = Foto(url, legenda, self.fotos)
        foto.ampliar.connect(self.lupa.abrir)
        return foto

    def _fotos(self, fotos: list[tuple[str, str]], nome: str, lado_a_lado: bool = False) -> QWidget | None:
        """As fotos de um item, cada uma com a legenda dela. No máximo duas por fileira."""
        if not fotos:
            return None
        quadro = QWidget()
        grade = QGridLayout(quadro)
        grade.setContentsMargins(0, 0, 0, 0)
        grade.setHorizontalSpacing(8)
        grade.setVerticalSpacing(3)
        colunas = 2 if lado_a_lado else 1
        for n, (url, legenda) in enumerate(fotos):
            fila, coluna = n // colunas * 2, n % colunas
            grade.addWidget(self._foto(url, f"{nome}: {legenda}." if legenda else f"{nome}."), fila, coluna)
            if legenda:
                texto = rotulo(esc(legenda[0].upper() + legenda[1:]), "Caption")
                texto.setFixedWidth(Foto.LADO.width())
                grade.addWidget(texto, fila + 1, coluna, Qt.AlignmentFlag.AlignTop)
        grade.setRowStretch(grade.rowCount(), 1)
        return quadro

    def _linha(self, conteudo: QWidget, fotos: QWidget | None, ir: dict | None = None) -> QWidget:
        linha = QWidget()
        lado = QHBoxLayout(linha)
        lado.setContentsMargins(0, 4, 0, 4)
        lado.setSpacing(14)
        textos = QVBoxLayout()
        textos.setSpacing(2)
        textos.addWidget(conteudo)
        if ir is not None:
            textos.addWidget(self._ir(ir), 0, Qt.AlignmentFlag.AlignLeft)
        textos.addStretch(1)
        if fotos is not None:
            lado.addWidget(fotos, 0, Qt.AlignmentFlag.AlignTop)
        lado.addLayout(textos, 1)
        return linha

    def _ir(self, parada: dict) -> QPushButton:
        botao = QPushButton(f"Na rota: {parada['titulo']}")
        botao.setObjectName("LinkDoGuia")
        botao.setCursor(Qt.CursorShape.PointingHandCursor)
        botao.setStyleSheet(
            f"QPushButton#LinkDoGuia{{background:transparent;border:0;padding:2px 30px;color:{cor('primary')};"
            "text-align:left}QPushButton#LinkDoGuia:hover,QPushButton#LinkDoGuia:focus{text-decoration:underline}")
        botao.clicked.connect(lambda: self.ir_para(parada["id"]))
        return botao

    def _item_da_rota(self, tipo: str, id: str, com_ir: bool = False, selo: bool = False) -> QWidget:
        """Linha com caixa, explicação e foto. selo: mostra o que é, para o meio do caminho."""
        nome, linhas = descrever(tipo, id)
        titulo, marca = nome, ""
        if selo:
            texto, nome_da_cor = SELO[tipo]
            titulo = nome.removeprefix("Troféu ")
            marca = f"<span style='color:{cor(nome_da_cor)};font-weight:700;font-size:12px'>{texto}</span>&nbsp; "
        corpo = f"{marca}<b>{esc(titulo)}</b>"
        corpo += "".join(f"<br><span style='color:{cor('ink-muted')}'>{esc(x)}</span>" for x in linhas)
        parada = rota.POR_ID.get(rota.parada_de(tipo, id)) if com_ir else None
        return self._linha(self._caixa(progress.chave(tipo, id), corpo, nome),
                           self._fotos(fotos_de(tipo, id), nome, lado_a_lado=selo), parada)

    def _itens(self, caixa: QVBoxLayout, tipo: str, ids: list[str], com_ir: bool = False) -> None:
        caixa.addWidget(Grade([self._item_da_rota(tipo, i, com_ir) for i in ids]))

    def _lista_dobrada(self, coluna: QVBoxLayout, titulo: str, tipo: str, ids: list[str]) -> Dobra:
        def montar(caixa: QVBoxLayout) -> None:
            self._itens(caixa, tipo, ids, com_ir=True)

        dobra = Dobra(titulo, montar)
        self._contar(dobra.botao.conta, [progress.chave(tipo, i) for i in ids])
        coluna.addWidget(dobra)
        return dobra

    # ------------------------------------------------------------- aba Rota
    def _aba_rota(self, coluna: QVBoxLayout) -> None:
        linha = QHBoxLayout()
        linha.setSpacing(8)
        self.busca = QLineEdit()
        self.busca.setPlaceholderText("Buscar emblema, tesouro, arma, lugar ou troféu…")
        self.busca.setClearButtonEnabled(True)
        continuar = QPushButton("Continuar de onde parei")
        continuar.setObjectName("PrimaryButton")
        continuar.clicked.connect(self.continuar)
        linha.addWidget(self.busca, 1)
        linha.addWidget(continuar)
        coluna.addLayout(linha)

        self._resultados = QWidget()
        QVBoxLayout(self._resultados).setContentsMargins(0, 0, 0, 0)
        self._resultados.hide()
        coluna.addWidget(self._resultados)

        self._cobertura = Dobra("Se eu seguir só a Rota, pego tudo?",
                                lambda c: self._pontos(c, guide_data.COBERTURA))
        coluna.addWidget(self._cobertura)

        self._lista_rota = QWidget()
        lista = QVBoxLayout(self._lista_rota)
        lista.setContentsMargins(0, 0, 0, 0)
        lista.setSpacing(10)
        fase = None
        for numero, dados in enumerate(rota.PARADAS, 1):
            if dados["fase"] != fase:
                fase = dados["fase"]
                lista.addWidget(rotulo(fase, "SectionTitle"))
            cartao = Parada(self, numero, dados)
            self._contar(cartao.dobra.botao.conta, cartao.chaves)
            self._paradas[dados["id"]] = cartao
            lista.addWidget(cartao.quadro)
        coluna.addWidget(self._lista_rota)

        self._espera_busca = QTimer(self)
        self._espera_busca.setSingleShot(True)
        self._espera_busca.setInterval(180)
        self._espera_busca.timeout.connect(self._buscar)
        self.busca.textChanged.connect(lambda: self._espera_busca.start())
        self._paradas[self._parada_atual()].dobra.abrir()

    def _parada_atual(self) -> str:
        for dados in rota.PARADAS:
            chaves = progress.chaves_da_parada(dados)
            if self._quantos(chaves) < len(chaves):
                return dados["id"]
        return rota.PARADAS[-1]["id"]

    def continuar(self) -> None:
        self.ir_para(self._parada_atual())

    def ir_para(self, parada_id: str) -> None:
        self.abrir_aba(0)
        if self.busca.text():
            self.busca.clear()
            self._buscar()
        cartao = self._paradas[parada_id]
        cartao.dobra.abrir()
        rolagem = self.pilha.widget(0).findChild(QScrollArea, "PageScroll")

        def rolar() -> None:
            y = cartao.quadro.mapTo(rolagem.widget(), cartao.quadro.rect().topLeft()).y()
            rolagem.verticalScrollBar().setValue(max(0, y - 8))

        QTimer.singleShot(60, self, rolar)  # espera o cartão ganhar a altura final
        cartao.dobra.botao.setFocus()

    def _montar_parada(self, cartao: Parada, caixa: QVBoxLayout) -> None:
        dados = cartao.dados
        for tipo, texto in dados["avisos"]:
            if tipo != "perdivel":
                caixa.addWidget(self._aviso(tipo, texto))
        if dados["chefes"]:
            def montar(c: QVBoxLayout) -> None:
                for nome, como in dados["chefes"]:
                    c.addWidget(rotulo(f"<b>{esc(nome)}</b><br>{esc(como)}"))

            caixa.addWidget(self._dobra_spoiler(f"Chefes e dicas ({len(dados['chefes'])})", montar))
        for nome, itens in dados["trechos"]:
            caixa.addWidget(rotulo(esc(nome), "CardTitle"))
            self._montar_trecho(caixa, dados, itens)
        if dados["ouro"]:
            caixa.addWidget(Dobra(f"Só pelo ouro: {len(dados['ouro'])} tesouros repetidos (não contam para troféu)",
                                  lambda c: self._montar_ouro(c, dados["ouro"])))
        if dados["capitulo"] and not dados["id"].startswith("pro"):
            caixa.addWidget(rotulo(f"<b>Rank S neste capítulo:</b> {esc(srank_data.meta(dados['capitulo']))}. "
                                   "Não precisa ser agora.", "Muted"))
        posicao = rota.PARADAS.index(dados)
        if posicao + 1 < len(rota.PARADAS):
            proxima = rota.PARADAS[posicao + 1]
            botao = QPushButton(f"Próxima parada: {proxima['titulo']}")
            botao.setObjectName("GhostButton")
            botao.clicked.connect(lambda: (cartao.dobra.abrir(False), self.ir_para(proxima["id"])))
            caixa.addWidget(botao, 0, Qt.AlignmentFlag.AlignLeft)

    def _montar_trecho(self, caixa: QVBoxLayout, dados: dict, itens: list[tuple]) -> None:
        """Em ordem de caminho. Lista comprida de um tipo só (loja, figuras) vai em duas colunas."""
        tipos = {i[0] for i in itens if i[0] != "trofeu"}
        if len(itens) > 6 and tipos and tipos <= {"figura", "roupa", "srank", "max", "arma"}:
            caixa.addWidget(Grade([self._item_da_rota(tipo, i[0], selo=True) for tipo, *i in itens]))
            return
        for tipo, iid, *texto in itens:
            if tipo != "passo":
                caixa.addWidget(self._item_da_rota(tipo, iid, selo=True))
                continue
            chave = progress.chave_na_rota(dados, tipo, iid)
            caixa.addWidget(self._linha(self._caixa(chave, esc(texto[0]), texto[0]),
                                        self._fotos(fotos_de("passo", f"{dados['id']}.{iid}"), "Nesta parte", lado_a_lado=True)))

    def _montar_ouro(self, caixa: QVBoxLayout, ouro: list[tuple[str, str, int]]) -> None:
        caixa.addWidget(Grade([
            self._linha(rotulo(f"<b>{esc(nome)}</b><br><span style='color:{cor('ink-muted')}'>{esc(onde)}</span>"),
                        self._fotos([(url_da_foto(foto), "")], nome))
            for nome, onde, foto in ouro]))

    def _buscar(self) -> None:
        caixa = self._resultados.layout()
        while caixa.count():
            velho = caixa.takeAt(0).widget()
            if velho is not None:
                self._esquecer(velho)
        termos = sem_acento(self.busca.text()).split()
        self._resultados.setVisible(bool(termos))
        self._lista_rota.setVisible(not termos)
        if not termos:
            return
        achados = [(tipo, i) for tipo, i, texto in self._indice() if all(t in texto for t in termos)]
        if not achados:
            caixa.addWidget(rotulo("Nada com esse nome. Tente o nome como aparece no jogo, em inglês.", "Muted"))
            return
        mais = f" Mostrando os primeiros {MAX_RESULTADOS}." if len(achados) > MAX_RESULTADOS else ""
        caixa.addWidget(rotulo(f"{len(achados)} resultado{'s' if len(achados) != 1 else ''}.{mais}", "Muted"))
        quadro, miolo = painel()
        for tipo, i in achados[:MAX_RESULTADOS]:
            miolo.addWidget(self._item_da_rota(tipo, i, com_ir=True))
        caixa.addWidget(quadro)

    def _esquecer(self, widget: QWidget) -> None:
        """Tira as caixas de um resultado antigo da lista antes de apagar."""
        mortas = set(widget.findChildren(CaixaMarcar))
        for chave, caixas in self._caixas.items():
            if mortas.intersection(caixas):
                self._caixas[chave] = [c for c in caixas if c not in mortas]
        widget.hide()
        self.fotos.esquecer(widget.findChildren(Foto))
        widget.deleteLater()

    def _indice(self) -> list[tuple[str, str, str]]:
        if not hasattr(self, "_indice_pronto"):
            self._indice_pronto = []
            for parada in rota.PARADAS:
                for tipo, i in itens_da_parada(parada):
                    if tipo in SELO:
                        nome, linhas = descrever(tipo, i)
                        self._indice_pronto.append(
                            (tipo, i, sem_acento(" ".join([SELO[tipo][0], nome, parada["titulo"], *linhas]))))
        return self._indice_pronto

    # ----------------------------------------------- abas de cada coletável
    def _por_capitulo(self, coluna: QVBoxLayout, tipo: str, dados: list[tuple], campo: int) -> None:
        """Uma dobra por capítulo, na ordem do jogo."""
        for capitulo in dict.fromkeys(d[campo] for d in dados):
            quadro, caixa = painel()
            self._lista_dobrada(caixa, f"Capítulo {capitulo}", tipo, [d[0] for d in dados if d[campo] == capitulo])
            coluna.addWidget(quadro)

    def _aba_emblemas(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "Os 30 BSAA Emblems", [
            "Troféu Badge of Honor, a roupa Tribal, a S.T.A.R.S. e várias figuras.",
            "São medalhas azuis. Acertou, ela quebra e a conta aparece na tela.",
            "Leve um rifle a partir do 2-1: vários ficam longe.",
            "Não há nenhum em 1-1, 2-3, 6-2 e 6-3."])
        self._por_capitulo(coluna, "emblema", emblema_data.EMBLEMAS, 1)

    def _aba_tesouros(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "Os 50 tesouros diferentes", [
            "Troféu They Belong in a Museum. Conta um de cada, e pode vender depois.",
            "Aqui está a primeira vez que cada um aparece. Os repetidos ficam no fim de cada capítulo da Rota.",
            "Pedra presa na parede ou no teto: atire nela e pegue no chão."])
        self._por_capitulo(coluna, "tesouro", tesouro_data.TESOUROS, 2)

    def _aba_armas(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "Stockpile: as 27 juntas", arma_data.REGRAS_STOCKPILE)
        for tipo in arma_data.TIPOS:
            quadro, caixa = painel()
            self._lista_dobrada(caixa, tipo, "arma", [a[0] for a in arma_data.ARMAS if a[2] == tipo])
            coluna.addWidget(quadro)
        caixa = self._secao(coluna, "Take It to the Max: as 18 no máximo", arma_data.REGRAS_MAX)
        self._lista_dobrada(caixa, "Ver as 18", "max", list(arma_data.MELHORAM))
        self._secao(coluna, "Onde juntar ouro", arma_data.OURO)
        self._secao(coluna, "Munição infinita", arma_data.MUNICAO_INFINITA)

    def _aba_extras(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "Exchange Points", extra_data.PONTOS)
        caixa = self._secao(coluna, "They're ACTION Figures!")
        self._lista_dobrada(caixa, "As 46 figuras", "figura", list(FIGURA))
        caixa = self._secao(coluna, "All Dressed Up")
        self._lista_dobrada(caixa, "As 8 roupas", "roupa", list(ROUPA))
        caixa = self._secao(coluna, "Egg Hunt", ["Os quatro no inventário ao mesmo tempo."])
        self._lista_dobrada(caixa, "Os 4 ovos", "ovo", list(OVO))

    def _aba_srank(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "Como funciona", srank_data.REGRAS)
        quadro, caixa = painel()
        self._itens(caixa, "srank", [m[0] for m in srank_data.METAS])
        coluna.addWidget(quadro)

    def _aba_perde(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "O que é perdível neste jogo", perde_data.VEREDITO)
        caixa = self._secao(coluna, "Só existe em certa situação")
        for nome, texto in perde_data.SO_EM_CERTA_SITUACAO:
            caixa.addWidget(rotulo(f"<b>{esc(nome)}.</b> {esc(texto)}"))
        self._secao(coluna, "Cuidados do jogo inteiro", perde_data.CUIDADOS)
        caixa = self._secao(coluna, "Capítulo por capítulo")
        for parada in rota.PARADAS:
            avisos = [texto for tipo, texto in parada["avisos"] if tipo == "perdivel"]
            if not avisos:
                continue
            caixa.addWidget(rotulo(esc(parada["titulo"]), "CardTitle"))
            for texto in avisos:
                caixa.addWidget(self._aviso("perdivel", texto))
            caixa.addWidget(self._ir(parada), 0, Qt.AlignmentFlag.AlignLeft)
        caixa = self._secao(coluna, "O que NÃO se perde")
        for nome, texto in perde_data.NAO_SE_PERDE:
            caixa.addWidget(rotulo(f"<b>{esc(nome)}.</b> {esc(texto)}"))

    # ---------------------------------------------------------- aba Troféus
    def _aba_trofeus(self, coluna: QVBoxLayout) -> None:
        linha = QHBoxLayout()
        linha.setSpacing(8)
        self.busca_trofeu = QLineEdit()
        self.busca_trofeu.setPlaceholderText("Buscar troféu…")
        self.filtro_trofeu = QComboBox()
        self.filtro_trofeu.addItem("Todos os grupos", "")
        for grupo in dict.fromkeys(t[3] for t in trofeu_data.TROFEUS):
            self.filtro_trofeu.addItem(grupo, grupo)
        self.esconder_feitos = QCheckBox("Esconder os que já tenho")
        linha.addWidget(self.busca_trofeu, 1)
        linha.addWidget(self.filtro_trofeu)
        linha.addWidget(self.esconder_feitos)
        coluna.addLayout(linha)
        for tid, nome, tier, grupo, pede in trofeu_data.TROFEUS:
            quadro, caixa = painel()
            chave = progress.chave("trofeu", tid)
            cabeca = QHBoxLayout()
            cabeca.addWidget(self._caixa(chave, f"<b>{esc(nome)}</b><br><span style='color:{cor('ink-muted')}'>{esc(pede)}</span>" + "".join(
                f"<br><span style='color:{cor('ink-muted')}'>{esc(x)}</span>" for x in trofeu_data.DICAS.get(tid, ())), nome), 1)
            medalha = etiqueta(tier.upper(), "ink")
            medalha.setStyleSheet(f"color:{TIER[tier]};font-weight:700;font-size:12px")
            cabeca.addWidget(medalha, 0, Qt.AlignmentFlag.AlignTop)
            caixa.addLayout(cabeca)
            caixa.addWidget(self._ir(rota.POR_ID[rota.parada_de("trofeu", tid)]), 0, Qt.AlignmentFlag.AlignLeft)
            coluna.addWidget(quadro)
            self._linhas_trofeu.append((quadro, sem_acento(f"{nome} {pede} {grupo}"), grupo, chave))
        self._sem_trofeu = rotulo("Nenhum troféu com esse filtro.", "Muted")
        self._sem_trofeu.hide()
        coluna.addWidget(self._sem_trofeu)
        self.busca_trofeu.textChanged.connect(self._filtrar_trofeus)
        self.filtro_trofeu.currentIndexChanged.connect(self._filtrar_trofeus)
        self.esconder_feitos.toggled.connect(self._filtrar_trofeus)

    def _filtrar_trofeus(self) -> None:
        texto = sem_acento(self.busca_trofeu.text()).strip()
        grupo = self.filtro_trofeu.currentData()
        esconder = self.esconder_feitos.isChecked()
        algum = False
        for quadro, busca, do_grupo, chave in self._linhas_trofeu:
            mostra = texto in busca and (not grupo or grupo == do_grupo) and not (esconder and chave in self._feitos)
            quadro.setVisible(mostra)
            algum = algum or mostra
        self._sem_trofeu.setVisible(not algum)

    # ------------------------------------------------------- aba Mais fácil
    def _aba_facil(self, coluna: QVBoxLayout) -> None:
        self._secao(coluna, "Quer menos sofrimento?", [facil_data.ABERTURA])
        for titulo, linhas in facil_data.BLOCOS:
            self._secao(coluna, titulo, linhas)
