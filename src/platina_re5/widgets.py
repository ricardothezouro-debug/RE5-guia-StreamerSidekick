"""Peças de tela do guia: caixa que quebra linha, foto, dobra e lupa."""

from __future__ import annotations

from pathlib import Path
from typing import Callable

from PySide6.QtCore import QPointF, QRect, QSize, Qt, Signal
from PySide6.QtGui import QColor, QImageReader, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (
    QCheckBox, QFrame, QGridLayout, QHBoxLayout, QLabel, QPushButton, QSizePolicy, QStyle, QStyleOptionButton,
    QVBoxLayout, QWidget,
)

from .cores import cor
from .fotos import credito


def rotulo(texto: str, nome: str = "", quebra: bool = True) -> QLabel:
    lbl = QLabel(texto)
    # Sem isto, texto sem marcação mostra o apóstrofo escapado como código.
    lbl.setTextFormat(Qt.TextFormat.RichText)
    if nome:
        lbl.setObjectName(nome)
    lbl.setWordWrap(quebra)
    return lbl


def etiqueta(texto: str, nome_da_cor: str) -> QLabel:
    lbl = QLabel(texto)
    lbl.setStyleSheet(f"color:{cor(nome_da_cor)};font-weight:700;font-size:12px")
    lbl.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
    return lbl


def painel() -> tuple[QFrame, QVBoxLayout]:
    quadro = QFrame()
    quadro.setObjectName("NeonPanel")
    caixa = QVBoxLayout(quadro)
    caixa.setContentsMargins(16, 12, 16, 14)
    caixa.setSpacing(8)
    return quadro, caixa


class CaixaMarcar(QCheckBox):
    """QCheckBox com texto que quebra linha. Clicar em qualquer ponto marca."""

    ALTURA_DA_CAIXA = 26

    def __init__(self, html: str, nome: str, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setAccessibleName(nome)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.legenda = QLabel(html, self)
        self.legenda.setWordWrap(True)
        self.legenda.setTextFormat(Qt.TextFormat.RichText)
        self.legenda.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        caixa = QVBoxLayout(self)
        caixa.setContentsMargins(30, 3, 4, 3)
        caixa.addWidget(self.legenda)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)

    def sizeHint(self) -> QSize:  # noqa: N802
        return self.layout().sizeHint()

    def minimumSizeHint(self) -> QSize:  # noqa: N802
        return QSize(100, self.layout().minimumSize().height())

    def hitButton(self, pos) -> bool:  # noqa: N802
        return self.rect().contains(pos)

    def paintEvent(self, evento) -> None:  # noqa: N802
        # Desenha a caixa na altura da primeira linha, mesmo com texto de várias linhas.
        opcao = QStyleOptionButton()
        self.initStyleOption(opcao)
        opcao.text = ""
        opcao.rect = QRect(0, 0, self.width(), self.ALTURA_DA_CAIXA)
        p = QPainter(self)
        self.style().drawControl(QStyle.ControlElement.CE_CheckBox, opcao, p, self)
        if not self.isChecked():
            return
        r = self.style().subElementRect(QStyle.SubElement.SE_CheckBoxIndicator, opcao, self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(QPen(QColor(cor("on-primary")), 2.2))
        p.drawPolyline([QPointF(r.left() + 4, r.center().y()), QPointF(r.left() + 8, r.bottom() - 4),
                        QPointF(r.right() - 3, r.top() + 4)])


class Foto(QLabel):
    """Miniatura que carrega sozinha. Clique abre grande; se falhou, tenta de novo."""

    LADO = QSize(208, 117)
    ampliar = Signal(str, str)  # caminho em disco, legenda

    def __init__(self, url: str, legenda: str, carregador, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._url, self._legenda, self._carregador = url, legenda, carregador
        self._arquivo: Path | None = None
        self.estado = ""
        self.setFixedSize(self.LADO)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setWordWrap(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setAccessibleName(f"Foto: {legenda}")
        self.setStyleSheet(f"background:{cor('sunken')};color:{cor('ink-faint')};font-size:12px")
        self.pedir()

    def pedir(self) -> None:
        self.estado = "carregando"
        self.setText("Carregando foto…")
        self._carregador.carregar(self._url, self._chegou, self._falhou)

    def _chegou(self, arquivo: Path) -> None:
        leitor = QImageReader(str(arquivo))
        tamanho = leitor.size()
        if tamanho.isValid():  # lê já reduzida: a rota tem centenas de fotos
            leitor.setScaledSize(tamanho.scaled(self.LADO, Qt.AspectRatioMode.KeepAspectRatio))
        imagem = leitor.read()
        if imagem.isNull():
            self._falhou("arquivo de imagem com defeito")
            arquivo.unlink(missing_ok=True)
            return
        self._arquivo = arquivo
        self.estado = "pronta"
        self.setText("")
        self.setPixmap(QPixmap.fromImage(imagem))
        self.setToolTip("Clique para ampliar")

    def _falhou(self, motivo: str) -> None:
        self.estado = "falhou"
        self.setText("A foto não carregou. Clique para tentar de novo.")
        self.setToolTip(motivo)

    def mouseReleaseEvent(self, evento) -> None:  # noqa: N802
        if self.estado == "pronta":
            self.ampliar.emit(str(self._arquivo), f"{self._legenda}\nFoto: {credito(self._url)}.")
        elif self.estado == "falhou":
            self.pedir()


class Lupa(QWidget):
    """A foto grande por cima da página. Clique ou Esc fecha."""

    def __init__(self, pagina: QWidget) -> None:
        super().__init__(pagina)
        self._pagina = pagina
        self._foto = QPixmap()
        self._legenda = ""
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.hide()

    def abrir(self, arquivo: str, legenda: str) -> None:
        self._foto = QPixmap(arquivo)
        self._legenda = legenda
        self.setGeometry(self._pagina.rect())
        self.show()
        self.raise_()
        self.setFocus()
        self.update()

    def paintEvent(self, _evento) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        fundo = QColor(cor("sunken"))
        fundo.setAlpha(235)
        p.fillRect(self.rect(), fundo)
        area = self.rect().adjusted(24, 24, -24, -84)
        if not self._foto.isNull() and area.isValid():
            alvo = self._foto.size().scaled(area.size(), Qt.AspectRatioMode.KeepAspectRatio)
            x = area.x() + (area.width() - alvo.width()) // 2
            y = area.y() + (area.height() - alvo.height()) // 2
            p.drawPixmap(x, y, alvo.width(), alvo.height(), self._foto)
        p.setPen(QColor(cor("ink")))
        p.drawText(self.rect().adjusted(24, self.height() - 76, -24, -8),
                   int(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop | Qt.TextFlag.TextWordWrap),
                   f"{self._legenda} Clique ou aperte Esc para fechar.")

    def mouseReleaseEvent(self, _evento) -> None:  # noqa: N802
        self.hide()

    def keyPressEvent(self, evento) -> None:  # noqa: N802
        self.hide() if evento.key() == Qt.Key.Key_Escape else super().keyPressEvent(evento)


class BotaoLinha(QPushButton):
    """Botão da largura toda com título que quebra linha e contagem à direita."""

    def __init__(self, titulo: str, nome_titulo: str = "CardTitle") -> None:
        super().__init__()
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setCheckable(True)
        self.setAccessibleName(titulo)
        self.setObjectName("DobraDoGuia")
        self.setStyleSheet(
            "QPushButton#DobraDoGuia{background:transparent;border:0;padding:0;text-align:left}"
            f"QPushButton#DobraDoGuia:focus{{border:1px solid {cor('primary')}}}")
        linha = QHBoxLayout(self)
        linha.setContentsMargins(4, 6, 4, 6)
        linha.setSpacing(10)
        self.seta = rotulo("▶", "Muted", quebra=False)
        self.seta.setStyleSheet("font-size:18px")
        self.seta.setFixedWidth(16)
        self.titulo = rotulo(titulo, nome_titulo)
        self.conta = rotulo("", "Muted", quebra=False)
        linha.addWidget(self.seta, 0)
        linha.addWidget(self.titulo, 1)
        linha.addWidget(self.conta, 0)
        for parte in (self.seta, self.titulo, self.conta):
            parte.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        self.toggled.connect(lambda aberta: self.seta.setText("▼" if aberta else "▶"))

    def sizeHint(self) -> QSize:  # noqa: N802
        return self.layout().sizeHint()

    def minimumSizeHint(self) -> QSize:  # noqa: N802
        return QSize(120, self.layout().minimumSize().height())


class Dobra(QWidget):
    """Bloco que abre e fecha. O miolo só é montado na primeira vez que abre."""

    def __init__(self, titulo: str, montar: Callable[[QVBoxLayout], None], nome_titulo: str = "CardTitle") -> None:
        super().__init__()
        self._montar = montar
        self.montada = False
        coluna = QVBoxLayout(self)
        coluna.setContentsMargins(0, 0, 0, 0)
        coluna.setSpacing(6)
        self.botao = BotaoLinha(titulo, nome_titulo)
        coluna.addWidget(self.botao)
        self.miolo = QWidget()
        self._caixa = QVBoxLayout(self.miolo)
        self._caixa.setContentsMargins(0, 0, 0, 0)
        self._caixa.setSpacing(8)
        self.miolo.hide()
        coluna.addWidget(self.miolo)
        self.botao.toggled.connect(self._virar)

    def _virar(self, aberta: bool) -> None:
        if aberta and not self.montada:
            self.montada = True
            self._montar(self._caixa)
        self.miolo.setVisible(aberta)

    def abrir(self, aberta: bool = True) -> None:
        self.botao.setChecked(aberta)

    @property
    def aberta(self) -> bool:
        return self.botao.isChecked()


class Grade(QWidget):
    """Itens curtos em duas colunas quando cabe, em uma quando a janela é estreita."""

    LARGURA_DUPLA = 820

    def __init__(self, itens: list[QWidget]) -> None:
        super().__init__()
        self._itens = itens
        self._colunas = 0
        self._grade = QGridLayout(self)
        self._grade.setContentsMargins(0, 0, 0, 0)
        self._grade.setHorizontalSpacing(24)
        self._grade.setVerticalSpacing(6)
        self._arrumar(1)

    def _arrumar(self, colunas: int) -> None:
        if colunas == self._colunas:
            return
        self._colunas = colunas
        for item in self._itens:
            self._grade.removeWidget(item)
        for n, item in enumerate(self._itens):
            self._grade.addWidget(item, n // colunas, n % colunas)
        self._grade.setColumnStretch(0, 1)
        self._grade.setColumnStretch(1, 1 if colunas == 2 else 0)

    def resizeEvent(self, evento) -> None:  # noqa: N802
        super().resizeEvent(evento)
        self._arrumar(2 if self.width() >= self.LARGURA_DUPLA else 1)
