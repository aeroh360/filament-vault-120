"""Planta do fundo: remendos A e B, travas C e D, placas do piso impresso e pes.

x = distancia da parede do lado do pano (ponta do duto); u = distancia da parede direita (mm).
Medidas dos remendos lidas das fotos de exemplo deste projeto (precisao de ~5 mm). Monocromatico.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
from shapely.geometry import Point, Polygon as P, box

OUT = os.path.dirname(os.path.abspath(__file__))
L, W = 783, 283
A = P([(125, 0), (156, 0), (236, 285), (205, 285)])
B = box(0, 37, 130, 74)
TRAVAS = {"C": box(316, 0, 466, 35), "D": box(316, 248, 466, 283)}      # posicao em x aproximada
JX, JU = [0, 248, 426.3, 604.7, 783], [0, 141.5, 283]
FUROS = [(271, 141.5), (475, 141.5), (679, 141.5)]
R_TOPO, R_BASE = 20, 16
PES = [(20, 55.5), (100, 55.5), (20, 141.5), (20, 223), (100, 223),
       (248, 60), (221, 141.5), (248, 223)] + [(x, u) for x in (426.3, 604.7, 763) for u in (60, 141.5, 223)]
PES[PES.index((426.3, 141.5))] = (423, 141.5)      # fora do furo da segunda torre


def altura(x, u):
    """38 no vidro, 32 inteiramente sobre um remendo, None se ficar na borda."""
    base = Point(x, u).buffer(R_BASE)
    for r in [A, B, *TRAVAS.values()]:
        if base.intersects(r):
            return 32 if r.contains(base) else None
    return 38


for x, u in PES:
    assert altura(x, u) is not None, ("pe na borda de remendo/trava", x, u)
    assert all(Point(x, u).distance(Point(f)) >= 30 + R_TOPO - 0.5 for f in FUROS), ("pe sob furo", x, u)
assert max(b - a for a, b in zip(JX, JX[1:])) <= 250

fig, ax = plt.subplots(figsize=(14, 6.6))
ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-45, L + 15); ax.set_ylim(W + 95, -55)      # u cresce para baixo: parede direita no alto
ax.add_patch(Rectangle((-1, -1), 785, 285, fc="none", ec="k", lw=2.5))
for nome, r, h in [("A", A, "///"), ("B", B, "\\\\\\")] + [(n, r, "xx") for n, r in TRAVAS.items()]:
    ax.add_patch(Polygon(list(r.exterior.coords), fc="#e6e6e6", ec="k", hatch=h, lw=0.8))
for nome, pos in {"A": (183, 118), "B": (60, 66), "C (trava)": (391, 18), "D (trava)": (391, 266)}.items():
    ax.text(*pos, nome, ha="center", va="center", fontsize=11, fontweight="bold", bbox=dict(fc="white", ec="none", pad=1))
for x in JX[1:-1]:
    ax.plot([x, x], [0, W], "k--", lw=1.3)
    ax.text(x, -10, f"{x:.0f}", ha="center", fontsize=9)
ax.plot([0, L], [JU[1], JU[1]], "k--", lw=1.3)
for x, u in FUROS:
    ax.add_patch(Circle((x, u), 30, fc="none", ec="k", lw=0.9))
ax.add_patch(Rectangle((43, 101.5), 80, 80, fc="none", ec="k", lw=0.9))
ax.add_patch(Rectangle((26.5, 76.5), 130, 130, fc="none", ec="k", lw=0.8, ls=":"))
ax.text(83, 125, "janela\ndo duto", ha="center", va="center", fontsize=8)
for i, (x, u) in enumerate(PES, 1):
    baixo = altura(x, u) == 32
    ax.add_patch(Circle((x, u), R_TOPO, fc="white" if baixo else "#333", ec="k", lw=2 if baixo else 0.8, zorder=5))
    ax.text(x, u, str(i), ha="center", va="center", fontsize=8, fontweight="bold", color="k" if baixo else "white", zorder=6)
ax.text(391, -32, "PAREDE DIREITA", ha="center", fontsize=10)
ax.text(-28, 141, "PAREDE DO PANO (ponta do duto)", rotation=90, ha="center", va="center", fontsize=10)
n32 = sum(altura(*p) == 32 for p in PES)
for i, t in enumerate([
        f"Circulo ESCURO = pe de 38 mm, no vidro ({len(PES) - n32}).   Circulo CLARO com numero = pe de 32 mm, em cima do remendo B ({n32}).",
        "Tracejado = emenda entre placas (8 placas; a maior tem 248 x 142 mm).   Pontilhado = flange do duto.",
        "Listrado = remendos A e B (6 mm).   Xadrez = travas C e D (posicao ao longo do comprimento aproximada)."]):
    ax.text(0, W + 30 + 22 * i, t, fontsize=10)
fig.savefig(os.path.join(OUT, "..", "desenhos", "planta-fundo.png"), dpi=130, bbox_inches="tight")
print("pes", len(PES), "de 32 mm:", n32)
