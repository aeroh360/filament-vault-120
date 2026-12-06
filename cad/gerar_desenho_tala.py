"""Onde colar a tala: tampa T virada, vista como fica na mesa (tons de cinza)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

W = 178
fig, ax = plt.subplots(figsize=(8, 10))
ax.add_patch(Rectangle((0, 0), W, 298, fc="#555555", ec="k", lw=2))
ax.add_patch(Rectangle((W - 137.5, 102), 94, 94, fc="white", ec="k", lw=2))
ax.add_patch(Circle((W - 18, 170), 10, fc="white", ec="k", lw=2))
ax.plot([0, W - 137.5], [149, 149], color="white", lw=2, ls="--")
ax.plot([W - 43.5, W], [149, 149], color="white", lw=2, ls="--")
# tala: x 11..41 a partir da borda do furo (espelhado), y 139..159
ax.add_patch(Rectangle((W - 41, 139), 30, 20, fc="white", ec="k", lw=4))
ax.text(W - 26, 149, "TALA", ha="center", va="center", fontsize=15, fontweight="bold")

def seta(txt, de, para):
    ax.annotate(txt, xy=para, xytext=de, fontsize=15, ha="center", va="center",
                arrowprops=dict(arrowstyle="->", lw=2.5))

seta("furo redondo\n(agora à DIREITA)", (240, 215), (W - 11, 176))
seta("cole a TALA\naqui", (240, 105), (W - 12, 141))
seta("emenda", (-45, 149), (2, 149))
ax.text(W / 2, 245, "metade B\n(em cima)", ha="center", color="white", fontsize=16)
ax.text(W / 2, 50, "metade A\n(embaixo)", ha="center", color="white", fontsize=16)
ax.set_title("A tampa VIRADA de cabeça para baixo\n(virada de lado, como página de livro)", fontsize=16, fontweight="bold")
ax.set_xlim(-80, 295)
ax.set_ylim(-8, 305)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "desenhos", "tala-posicao.png"), dpi=110)
