"""Tampa R em vidro (desenho para a vidracaria) e tampa T impressa em duas metades. Sem --stl, so' desenhos.

T: 178 x 298 x 6, abertura 100 x 100 (gaveta) e furo O20 (cabos); emenda a meia madeira em y = 149.
"""
import os
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from shapely.affinity import scale as esc
from shapely.geometry import box
import gerar_gaveta as g
from gerar_piso_teste import desenhar

LT, LR, D, E, MEIO, SOBRE = 178.0, 619.0, 298.0, 6.0, 149.0, 5.0
ABERTURA = box(43.5, 102, 137.5, 196).buffer(3)          # 100 x 100, cantos R3
FURO = g.C(10, 18, 170)
T = box(0, 0, LT, D).difference(ABERTURA).difference(FURO)


def corte(y0, y1):
    return T.intersection(box(-1, y0, LT + 1, y1))


def metade_a():       # a de baixo da emenda fica com a metade inferior avancando
    return [(corte(0, MEIO + SOBRE), 0.0, E / 2), (corte(0, MEIO - SOBRE), E / 2, E)]


def metade_b():       # modelada ja' virada (face de cima na mesa): a camada cheia fica embaixo, sem suporte
    espelho = lambda f: esc(f, 1, -1, origin=(0, 0))
    return [(espelho(corte(MEIO - SOBRE + 0.2, D)), 0.0, E / 2), (espelho(corte(MEIO + SOBRE + 0.2, D)), E / 2, E)]


def cota(ax, x0, y0, x1, y1, txt, dx=0, dy=0):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<->", lw=0.8))
    ax.text((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy, txt, ha="center", va="center", fontsize=9,
            bbox=dict(fc="white", ec="none", pad=1))


def vidro():
    fig, ax = plt.subplots(figsize=(11.7, 8.27))
    ax.add_patch(Rectangle((0, 0), LR, D, fc="#eeeeee", ec="k", lw=2))
    cota(ax, 0, -35, LR, -35, "619 mm")
    cota(ax, -35, 0, -35, D, "298 mm")
    ax.text(LR / 2, D / 2, "VIDRO LISO\nsem furos e sem recortes", ha="center", va="center", fontsize=14)
    ax.text(0, D + 90, "PEDIDO: 1 vidro comum incolor, 4 mm", fontsize=16, fontweight="bold")
    ax.text(0, D + 55, "Medida: 619 x 298 mm   (tolerancia: ate 1 mm para MENOS, nunca para mais)", fontsize=12)
    ax.text(0, D + 25, "Bordas LAPIDADAS (sem canto vivo). Cantos em esquadro.", fontsize=12)
    ax.set_xlim(-70, LR + 20); ax.set_ylim(-80, D + 130); ax.set_aspect("equal"); ax.axis("off")
    fig.tight_layout()
    fig.savefig(os.path.join(g.DES_DIR, "vidro_tampa_vidracaria.pdf"))
    fig.savefig(os.path.join(g.DES_DIR, "vidro_tampa_vidracaria.png"), dpi=110)


def conjunto():
    fig, ax = plt.subplots(figsize=(14, 6.4))
    desenhar(ax, corte(0, MEIO), fc="#9a9a9a", ec="k", lw=1.2)
    desenhar(ax, corte(MEIO, D), fc="#c4c4c4", ec="k", lw=1.2)
    ax.plot([0, LT], [MEIO - SOBRE, MEIO - SOBRE], "k:", lw=1)
    ax.plot([0, LT], [MEIO + SOBRE, MEIO + SOBRE], "k:", lw=1)
    ax.add_patch(Rectangle((30.5, 89), 120, 120, fc="none", ec="k", lw=1.2, ls="--"))
    ax.add_patch(Rectangle((LT + 1, 0), LR, D, fc="#f4f4f4", ec="k", lw=1.2, hatch="//", alpha=0.5))
    for txt, x, y in [("METADE A", 89, 55), ("METADE B", 89, 260), ("abertura\n100 x 100\n(gaveta)", 90.5, 150),
                      ("cabos O20", 24, 192), ("TAMPA R: VIDRO 619 x 298 x 4", LT + 1 + LR / 2, D / 2)]:
        ax.text(x, y, txt, ha="center", va="center", fontsize=10, bbox=dict(fc="white", ec="none", pad=2))
    cota(ax, 0, -22, LT, -22, "178")
    cota(ax, LT + 1, -22, LT + 1 + LR, -22, "619")
    cota(ax, 0, D + 24, LT + 1 + LR, D + 24, "798 no total (1 mm entre as duas)")
    cota(ax, -24, 0, -24, MEIO, "149")
    cota(ax, -24, MEIO, -24, D, "149")
    ax.set_title("Vista de cima. T impressa (esquerda, ponta do duto) e R de vidro. Pontilhado = emenda. Tracejado = flange da tampa da gaveta.")
    ax.set_xlim(-50, LT + LR + 20); ax.set_ylim(-45, D + 45); ax.set_aspect("equal"); ax.axis("off")
    fig.tight_layout()
    fig.savefig(os.path.join(g.DES_DIR, "previa-tampas.png"), dpi=110)


if __name__ == "__main__":
    vidro()
    conjunto()
    # ponte: sai deitada (12 de altura na mesa), 250 x 16,5; apoia nas travas, 15 mm abaixo da borda + EPDM
    ponte = [(box(0, 0, 250, 16.5), 0.0, 12.0)]
    # tala: colada sob a emenda entre o vidro da ponta e a abertura (sem tocar o furo dos cabos)
    tala = [(box(0, 0, 30, 20), 0.0, 3.0)]
    for nome, cam in [("tampa-T-A", metade_a()), ("tampa-T-B", metade_b()), ("ponte", ponte), ("tala", tala)]:
        print(f"{nome}: solido {g.volume(cam):.0f} cm3")
        if "--stl" in sys.argv:
            g.gb.gravar(g.malha(cam), os.path.join(g.STL_DIR, nome + ".stl"))
