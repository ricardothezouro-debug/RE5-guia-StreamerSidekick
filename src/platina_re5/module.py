"""Entrada do plugin para o Streamer Sidekick."""

from __future__ import annotations

from dataclasses import dataclass

from . import guide_data


@dataclass(frozen=True)
class ModuleInfo:
    module_id: str
    title: str
    subtitle: str
    status: str
    accent: str


def module_info():
    from .progress import chaves_por_tipo
    from .storage import load_progress

    trofeus = chaves_por_tipo()["trofeu"]
    feitos = load_progress()
    dados = dict(
        module_id=guide_data.GUIDE_ID, title=guide_data.GAME_NAME, subtitle=guide_data.GAME_SUBTITLE,
        status=f"{sum(c in feitos for c in trofeus)}/{len(trofeus)} troféus", accent=guide_data.ACCENT)
    try:
        from streamer_sidekick.core.modules import ModuleInfo as DoSidekick  # type: ignore

        return DoSidekick(**dados)
    except (ImportError, TypeError):
        return ModuleInfo(**dados)


def help_text() -> str:
    from .paths import guide_dir_label

    return (
        "Guia de platina de RESIDENT EVIL 5, versão de PS4, em português.\n\n"
        "A rota segue o jogo capítulo por capítulo. Abra o capítulo que vai jogar: emblemas, tesouros, "
        "armas e os troféus que valem a pena ali aparecem na ordem do caminho, com foto.\n\n"
        "Nenhum troféu se perde de vez, porque todo capítulo pode ser repetido. O que se perde naquela "
        "visita aparece com a marca PERDÍVEL, mesmo com o capítulo fechado.\n\n"
        "São duas vezes o jogo: Veteran e Professional. A aba Mais fácil mostra outro caminho.\n\n"
        f"O progresso fica em {guide_dir_label()}, fora da pasta do guia."
    )


def build_page(config=None):
    from .page import GuidePage

    return GuidePage()
