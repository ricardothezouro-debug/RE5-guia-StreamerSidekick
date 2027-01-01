"""Cores do design system do Sidekick, com reserva para rodar sozinho."""

from __future__ import annotations

_RESERVA = {
    "canvas": "#120A24", "sunken": "#0B0716", "surface": "#161029", "surface-raised": "#211839",
    "hairline": "#352A54", "hairline-strong": "#4B3E72", "control-border": "#7465A0",
    "ink": "#F4F0FF", "ink-muted": "#BCB2DA", "ink-faint": "#9388B6",
    "primary": "#37F2FF", "on-primary": "#04131A", "success": "#B9FF43",
    "warning": "#FFC857", "danger": "#FF5C7A",
}
TIER = {"bronze": "#CD7F32", "prata": "#C0C0C0", "ouro": "#FFD700", "platina": "#E5E4E2"}


def cor(nome: str) -> str:
    try:
        from streamer_sidekick.ui import tokens  # type: ignore

        return tokens.hex_(nome)
    except (ImportError, AttributeError, KeyError):
        return _RESERVA[nome]
