"""PDF de uma folha A4 so' da chapa de PVC espumado (piso do plenum), para o fornecedor.

Sem nome de projeto nem contatos. Uso: python gerar_pdf_fornecedor.py
"""
import os
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch
from desenho_vault120 import V

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "desenhos")
MDF = len(sys.argv) > 1 and sys.argv[1] == "mdf"
MAT = "MDF 6 mm" if MDF else "PVC ESPUMADO 10 mm"
MAT_L = "MDF 6 mm" if MDF else "PVC espumado 10 mm"
PW, PH, CH = 783, 283, 12          # chapa e chanfro
HX, HY, HD = [271, 475, 679], 141.5, 60
WX0, WX1, WY0, WY1, WR = 43, 123, 101.5, 181.5, 5

fig = plt.figure(figsize=(297 / 25.4, 210 / 25.4))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 297); ax.set_ylim(0, 210); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Rectangle((5, 5), 287, 200, fc="none", ec="k", lw=0.9))
ax.text(10, 202, f"CHAPA DE {MAT} - DESENHO PARA CORTE", fontsize=12, fontweight="bold", va="center")
ax.text(10, 197, "Peca unica, quantidade 1.  Cotas em mm.  Origem (0;0) = canto inferior esquerdo, marcado com um ponto.", fontsize=6.5, va="center")

# ---- vista principal 1:3
P = V(ax, 20, 100, 0.2857)
outline = [(CH, 0), (PW - CH, 0), (PW, CH), (PW, PH - CH), (PW - CH, PH), (CH, PH), (0, PH - CH), (0, CH)]
ax.add_patch(Polygon([(P.X(x), P.Y(y)) for x, y in outline], closed=True, fc="#f2f2f2", ec="k", lw=1.0, zorder=2))
for x in HX:
    P.circ(x, HY, HD / 2, fc="white", lw=0.9, z=4)
    P.line([(x - 40, HY), (x + 40, HY)], lw=0.3, ls=(0, (6, 2, 1, 2)), z=6)
    P.line([(x, HY - 40), (x, HY + 40)], lw=0.3, ls=(0, (6, 2, 1, 2)), z=6)
    P.t(x, HY + 15, "Ø60", size=5.5, z=9)
ax.add_patch(FancyBboxPatch((P.X(WX0) + WR * 0.2857, P.Y(WY0) + WR * 0.2857), (WX1 - WX0 - 2 * WR) * 0.2857, (WY1 - WY0 - 2 * WR) * 0.2857,
                            boxstyle=f"round,pad={WR * 0.2857},rounding_size={WR * 0.2857}", fc="white", ec="k", lw=0.9, zorder=4))
P.t((WX0 + WX1) / 2, (WY0 + WY1) / 2, "80 x 80", size=5.5, z=9)
ax.plot([P.X(0)], [P.Y(0)], marker="o", ms=4, c="k", zorder=10)
# cotas
P.hdim(0, PW, PH, 3.5, "783  (+1 / -0)", 6)
P.vdim(0, PH, 0, -5, "283  (+1 / -0)", 6)
P.hdim(0, 271, 0, -4, "271", 6)
P.hdim(271, 475, 0, -9, "204", 6)
P.hdim(475, 679, 0, -9, "204", 6)
P.hdim(679, PW, 0, -4, "104", 6)
P.vdim(0, HY, PW, 5, "141,5", 6)
P.vdim(WY0, WY1, WX1, 4, "80", 6)
P.hdim(WX0, WX1, WY1, 4, "80", 6)
P.hdim(0, WX0, WY0, -5, "43", 6)
P.vdim(0, WY0, 20, -4, "101,5", 6) if False else None
ax.text(20, 83, "VISTA PRINCIPAL - esc. 1:3,5", fontsize=7, fontweight="bold")

# ---- detalhe do canto 2:1
D = V(ax, 22, 33, 1.5)
poly = [(0, 30), (0, CH), (CH, 0), (30, 0), (30, 30)]
ax.add_patch(Polygon([(D.X(x), D.Y(y)) for x, y in poly], closed=True, fc="#f2f2f2", ec="k", lw=1.0, zorder=2))
D.line([(0, 30), (0, 40)], lw=0.3, ls=(0, (6, 2, 1, 2))) if False else None
D.hdim(0, CH, 0, -4, "12", 6)
D.vdim(0, CH, 0, -5, "12", 6)
D.t(34, 20, "chanfro a 45 graus", size=6, ha="left")
D.t(34, 10, "nos 4 cantos", size=6, ha="left")
ax.text(14, 22, "DETALHE DO CANTO - esc. 1,5:1", fontsize=7, fontweight="bold")

# ---- tabela de furos e janela
tx, ty = 122, 78
ax.text(tx, ty, "FUROS E JANELA (referencia: canto inferior esquerdo)", fontsize=7, fontweight="bold")
rows = [("Item", "Qtd", "Forma", "Centro x ; y", "Tolerancia"),
        ("F1", "1", "Furo Ø60", "271 ; 141,5", "+0,5 / -0 ; pos. ±0,5"),
        ("F2", "1", "Furo Ø60", "475 ; 141,5", "+0,5 / -0 ; pos. ±0,5"),
        ("F3", "1", "Furo Ø60", "679 ; 141,5", "+0,5 / -0 ; pos. ±0,5"),
        ("J1", "1", "Janela 80 x 80, cantos R5", "83 ; 141,5", "±0,5"),
        ("C", "4", "Chanfro 12 x 12 a 45 graus", "4 cantos", "±1")]
colx = [tx, tx + 11, tx + 22, tx + 74, tx + 108]
for i, r in enumerate(rows):
    y = ty - 6 - i * 5.2
    for c, x in zip(r, colx):
        ax.text(x, y, c, fontsize=6 if i else 6.3, fontweight=None if i else "bold", va="center")
    ax.plot([tx, tx + 160], [y - 2.6, y - 2.6], lw=0.3, c="k")

# ---- notas
ax.text(tx, 38.5, "ESPECIFICACAO", fontsize=7, fontweight="bold")
if MDF:
    notas = [
        "Material: MDF BP branco (melamina nas DUAS faces) de 6 mm. Se nao houver, MDF cru de 6 mm",
        "(aceito 6 a 9 mm; informar a espessura real). Uso interno, ambiente seco: nao precisa ser RU.",
        "Dimensao externa 783 x 283 mm com tolerancia +1 / -0 mm: pode vir ate 1 mm MAIOR, nunca",
        "menor (ajuste final na lixa). Chapa plana, sem empenamento.",
        "Corte em seccionadora, fresa/router CNC ou laser (bordas queimadas sao aceitaveis).",
        "Bordas sem lascas. Os furos e a janela precisam ter as paredes lisas (serao seladas).",
        "Se nao executarem furos, janela e chanfros, entregar so' o retangulo 783 x 283 mm.",
    ]
else:
    notas = [
        "Material: PVC espumado (tambem vendido como PVC expandido / Sintra / Forex), branco, liso,",
        "espessura 10 mm (aceito 9 a 11 mm; informar a espessura real da chapa entregue).",
        "Dimensao externa 783 x 283 mm com tolerancia +1 / -0 mm: pode vir ate 1 mm MAIOR, nunca",
        "menor (o ajuste final e' feito na lixa). Chapa plana, sem empenamento.",
        "Corte em fresa/router CNC, serra de mesa ou tico-tico. NAO cortar a laser: o PVC libera",
        "gas corrosivo e toxico.  Bordas sem rebarba e sem derretimento.",
        "Entregar plana (nao dobrar nem enrolar). Se nao executarem furos, janela e chanfros, entregar",
        "so' a chapa retangular 783 x 283 mm.",
    ]
for i, l in enumerate(notas):
    ax.text(tx, 33.5 - i * 3.7, l, fontsize=5.6, va="center")

# carimbo
ax.add_patch(Rectangle((10, 7), 92, 12, fc="white", ec="k", lw=0.7))
ax.plot([10, 102], [13, 13], lw=0.4, c="k")
ax.text(13, 16, f"Chapa de {MAT_L} - corte sob medida", fontsize=5.6, va="center")
ax.text(13, 10, "Rev. A - 30/11/2026   Esc. 1:3,5 / 1,5:1   Cotas em mm", fontsize=5.6, va="center")

nome = "chapa_mdf_fornecedor" if MDF else "chapa_pvc_fornecedor"
fig.savefig(os.path.join(OUT, nome + ".pdf"))
fig.savefig(os.path.join(OUT, nome + ".png"), dpi=130)
print("ok")
