"""Passo a passo da montagem da tampa T (desenho em tons de cinza, com rotulos)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "desenhos")
ESC, CLA, VID, BCO = "#6e6e6e", "#c9c9c9", "#e9e9e9", "white"


def ret(ax, x, y, w, h, fc, **kw):
    kw.setdefault("ec", "k")
    kw.setdefault("lw", 1.5)
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, **kw))


def txt(ax, x, y, s, size=13, **kw):
    kw.setdefault("ha", "center")
    kw.setdefault("va", "center")
    ax.text(x, y, s, fontsize=size, **kw)


def seta(ax, de, para, s, size=12):
    ax.annotate(s, xy=para, xytext=de, fontsize=size, ha="center", va="center",
                arrowprops=dict(arrowstyle="->", lw=1.8))


def vista_de_cima(ax, apagado=False):
    ret(ax, 0, 0, 178, 149, ESC)
    ret(ax, 0, 149, 178, 149, CLA)
    ret(ax, 43.5, 102, 94, 94, BCO)
    ax.add_patch(Circle((18, 170), 10, fc=BCO, ec="k", lw=1.5))


fig, axs = plt.subplots(2, 2, figsize=(14, 12))
for a in axs.flat:
    a.set_aspect("equal")
    a.axis("off")

# 1: corte da emenda
a = axs[0, 0]
a.set_title("1. ENCAIXAR: primeiro a A, depois a B por cima\n(corte da emenda, visto de lado)", fontsize=14, fontweight="bold")
ret(a, 0, 20, 45, 30, ESC)          # A cheia
ret(a, 45, 20, 30, 15, ESC)         # lingueta A embaixo
# B inteira, ainda no ar (uma peca so')
a.add_patch(Polygon([(45, 77), (45, 92), (120, 92), (120, 62), (75, 62), (75, 77)], fc=CLA, ec="k", lw=1.5))
a.annotate("", xy=(60, 38), xytext=(60, 72), arrowprops=dict(arrowstyle="->", lw=2.5))
txt(a, 20, 35, "A", 22, color="white", fontweight="bold")
txt(a, 100, 77, "B", 22, fontweight="bold")
txt(a, 60, 8, "o degrau da B deita sobre o degrau da A", 12)
txt(a, 60, 108, "A: face que tocou a mesa fica PARA BAIXO\nB: face que tocou a mesa fica PARA CIMA", 12)
a.set_xlim(-5, 125)
a.set_ylim(0, 118)

# 2: tala (vista por baixo, desenhada como planta)
a = axs[0, 1]
a.set_title("2. COLAR A TALA por baixo da emenda\n(desenho visto de cima: ela fica escondida embaixo)", fontsize=14, fontweight="bold")
vista_de_cima(a)
ret(a, 11, 139, 30, 20, BCO, hatch="xxx", lw=2.5)
seta(a, (-75, 90), (14, 141), "TALA\n(cola nas duas\nmetades)")
seta(a, (-65, 235), (10, 175), "furo dos\ncabos")
txt(a, 90, 60, "A (frente)", 14, color="white")
txt(a, 90, 250, "B (fundo)", 14)
txt(a, 90, -22, "este lado (esquerdo) fica na PONTA do aquario", 12)
a.set_xlim(-120, 190)
a.set_ylim(-35, 305)

# 3: ponte, aquario visto de cima, sem tampa
a = axs[1, 0]
a.set_title("3. POR A PONTE atravessada nas duas travas\n(aquario aberto, visto de cima)", fontsize=14, fontweight="bold")
ret(a, 0, 0, 330, 300, BCO, lw=4)
ret(a, 33, 256, 297, 36, VID)
ret(a, 33, 8, 297, 36, VID)
ret(a, 152, 25, 12, 250, ESC)
txt(a, 255, 274, "trava do fundo", 12)
txt(a, 255, 26, "trava da frente", 12)
seta(a, (255, 150), (166, 150), "PONTE\nem pe\n(16,5 de altura)")
a.annotate("", xy=(152, 105), xytext=(0, 105), arrowprops=dict(arrowstyle="<->", lw=1.5))
txt(a, 76, 122, "uns 15 cm", 12)
txt(a, -8, 150, "ponta do duto", 12, rotation=90)
a.set_xlim(-25, 340)
a.set_ylim(-10, 310)

# 4: corte final
a = axs[1, 1]
a.set_title("4. APOIAR A TAMPA na borda, com EPDM\n(corte olhando da ponta)", fontsize=14, fontweight="bold")
ret(a, 0, 0, 8, 90, VID)
ret(a, 292, 0, 8, 90, VID)
ret(a, 8, 62, 40, 8, VID)           # travas
ret(a, 252, 62, 40, 8, VID)
ret(a, 25, 70, 250, 16.5, ESC)      # ponte
ret(a, 0, 90, 8, 4, "k")
ret(a, 292, 90, 8, 4, "k")
ret(a, 0, 94, 150, 10, ESC)
ret(a, 150, 94, 150, 10, CLA)
seta(a, (75, 140), (75, 105), "tampa A")
seta(a, (225, 140), (225, 105), "tampa B")
seta(a, (150, 40), (150, 70), "ponte (embaixo da emenda)")
seta(a, (35, 25), (25, 62), "trava")
seta(a, (320, 125), (298, 93), "EPDM")
a.set_xlim(-20, 350)
a.set_ylim(0, 160)

fig.tight_layout()
fig.savefig(os.path.join(AQUI, "montagem-tampa.png"), dpi=110)
