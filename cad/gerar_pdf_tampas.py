"""PDF A4 das duas tampas (T e R) em MDF 6 mm, corte a laser, para pedir orcamento.

Aquario 800 x 300 mm externos (vao interno 785 x 285, vidro ~7,5). Tampas 1 mm menores por lado.
Tampa T: fixa, sobre a zona tecnica (abertura 100 x 100 para a gaveta de silica + furo de cabos).
Tampa R: lisa. Origem de cada peca = canto inferior esquerdo, vista de cima, frente do aquario embaixo.
Uso: python gerar_pdf_tampas.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from desenho_vault120 import V

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "desenhos")
LT, LR, D, GAP = 178, 619, 298, 1        # tampa T, tampa R, profundidade, folga entre as duas
TOTAL = LT + GAP + LR                    # 798
# centro da gaveta = centro da janela do piso: x 90,5 / y 149 (a partir do canto da tampa)
AB_X0, AB_Y0, AB_L = 40.5, 99.0, 100.0   # abertura 100 x 100
FURO_X, FURO_Y, FURO_D = 155.0, 225.0, 20.0

fig = plt.figure(figsize=(297 / 25.4, 210 / 25.4))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 297); ax.set_ylim(0, 210); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((5, 5), 287, 200, fc="none", ec="k", lw=0.9))
ax.text(10, 202, "DUAS TAMPAS DE MDF 6 mm - DESENHO PARA CORTE A LASER", fontsize=12, fontweight="bold", va="center")
ax.text(10, 197, "Tampa T com 2 recortes; tampa R lisa. Vista de cima. Cotas em mm. Origem (0;0) de cada peca = canto inferior esquerdo.", fontsize=6.3, va="center")

# ---- vista de topo (as duas lado a lado), esc. 0,3
P = V(ax, 28, 92, 0.3)
P.rect(0, 0, LT, D, fc="#f2f2f2", lw=1.0)
P.rect(LT + GAP, 0, TOTAL, D, fc="#f2f2f2", lw=1.0)
P.rect(AB_X0, AB_Y0, AB_X0 + AB_L, AB_Y0 + AB_L, fc="white", lw=1.0, z=4)
P.circ(FURO_X, FURO_Y, FURO_D / 2, fc="white", lw=1.0, z=4)
ax.plot([P.X(0)], [P.Y(0)], marker="o", ms=4, c="k", zorder=10)
P.t(LT / 2, 40, "TAMPA T", size=8, z=9)
P.t(LT / 2, 20, "178 x 298", size=6.5, z=9)
P.t(AB_X0 + AB_L / 2, AB_Y0 + AB_L / 2, "A\n100 x 100", size=6, z=9)
P.t(FURO_X - 1, FURO_Y + 20, "B  Ø20", size=6, z=9)
P.t(LT + GAP + LR / 2, D / 2 + 10, "TAMPA R", size=9, z=9)
P.t(LT + GAP + LR / 2, D / 2 - 10, "619 x 298  (lisa)", size=7, z=9)
P.t(LT + GAP + LR / 2, 25, "frente do aquario (embaixo)", size=5.5, z=9)
P.hdim(0, LT, D, 3.5, "178", 6.3)
P.hdim(LT + GAP, TOTAL, D, 3.5, "619", 6.3)
P.hdim(0, TOTAL, D, 9.5, "798 no total (as duas lado a lado, com 1 mm entre elas)", 6.3)
P.vdim(0, D, 0, -4, "298", 6.3)
P.hdim(0, AB_X0, AB_Y0, -3.5, "40,5", 5.5)
P.vdim(0, AB_Y0, AB_X0 + AB_L, 3.5, "99", 5.5)
P.hdim(AB_X0, AB_X0 + AB_L, AB_Y0 + AB_L, 3, "100", 5.5)
ax.text(28, 86, "VISTA DE CIMA - esc. 1:3,3", fontsize=7, fontweight="bold")

# ---- tabela
tx, ty = 28, 77
ax.text(tx, ty, "LISTA DE PECAS E RECORTES", fontsize=7.5, fontweight="bold")
rows = [("Item", "Qtd", "Descricao", "Posicao (x ; y)", "Tolerancia"),
        ("Tampa T", "1", "retangulo 178 x 298 x 6 mm", "-", "±1"),
        ("Tampa R", "1", "retangulo 619 x 298 x 6 mm, sem recortes", "-", "±1"),
        ("A (na T)", "1", "abertura 100 x 100, cantos R3", "canto inf. esq. (40,5 ; 99)", "±0,3"),
        ("B (na T)", "1", "furo Ø20", "centro (155 ; 225)", "±0,3")]
colx = [tx, tx + 20, tx + 32, tx + 118, tx + 170]
for i, r in enumerate(rows):
    y = ty - 6 - i * 5.0
    for c, x in zip(r, colx):
        ax.text(x, y, c, fontsize=6.0 if i else 6.4, fontweight=None if i else "bold", va="center")
    ax.plot([tx, tx + 255], [y - 2.5, y - 2.5], lw=0.3, c="k")

ax.text(tx, 43, "ESPECIFICACAO", fontsize=7.5, fontweight="bold")
notas = [
    "Material: MDF BP branco (melamina nas DUAS faces) de 6 mm. Se nao houver, MDF cru de 6 mm",
    "(aceito 6 a 9 mm; informar a espessura real da chapa entregue). Uso interno, ambiente seco.",
    "Corte a laser: bordas queimadas sao aceitaveis (serao seladas com tinta). Chapa plana, sem empenamento.",
    "Cantos externos vivos (sem arredondar). Os recortes A e B ficam SO' na tampa T; a R e' lisa.",
    "A pos. de A e B e' medida a partir do canto inferior esquerdo de cada peca, vista de cima, como no desenho.",
    "As duas pecas devem ter a mesma profundidade (298 mm) e a mesma espessura.",
    "Se possivel, cortar na mesma chapa e no mesmo pedido da peca do piso ja' em orcamento.",
]
for i, l in enumerate(notas):
    ax.text(tx, 37.5 - i * 4.4, l, fontsize=5.8, va="center")

ax.add_patch(Rectangle((205, 8), 84, 12, fc="white", ec="k", lw=0.7))
ax.plot([205, 289], [14, 14], lw=0.4, c="k")
ax.text(208, 17, "Duas tampas de MDF 6 mm - laser", fontsize=5.6, va="center")
ax.text(208, 11, "Rev. B - 30/11/2026   Esc. 1:3,3   Cotas em mm", fontsize=5.6, va="center")

fig.savefig(os.path.join(OUT, "tampas_mdf_fornecedor.pdf"))
fig.savefig(os.path.join(OUT, "tampas_mdf_fornecedor.png"), dpi=130)
print("ok")
