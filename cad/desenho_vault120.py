"""Desenho tecnico do Filament Vault 120 (aquario 800 x 300 x 500 mm) - Rev. C.

Gera 4 folhas A3 em PDF + PNG (vault120_folha1..4). Monocromatico, com hachuras e
tipos de linha (nada depende de cor). Medidas em mm; todas saem
dos parametros do topo (os mesmos de gerar_gaveta.py).
Uso: python desenho_vault120.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
from matplotlib.backends.backend_pdf import PdfPages

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "desenhos")
plt.rcParams.update({"font.family": "DejaVu Sans", "hatch.linewidth": 0.35, "pdf.fonttype": 42})

# ---------------- parametros (mm) ----------------
L, W = 800, 300                    # aquario externo (vao interno medido: 785 x 285)
G, GB = 7.5, 6.0                   # parede lateral (do vao medido) e fundo
TRAVA_W = 35                       # largura da trava de vidro do topo (a medir)
FEET_H = 40.0                      # pes do piso
Z_PLEN = GB + FEET_H               # 46: topo dos pes
PLATE_T = 6.0                      # MDF
Z_PLATE = Z_PLEN + PLATE_T         # 52: topo do piso
ROLL, SPC, NR = 65, 4, 5           # rolo, espacador, rolos por torre
STACK_TOP = Z_PLATE + NR * ROLL + (NR - 1) * SPC          # 393
TX = [279.5, 483.5, 687.5]         # centros das torres (x externo)
CY = 150.0
CX = 91.5                          # eixo da unidade (centro da janela do piso)
R_ROLL, R_HUB = 100, 27.5
RIM = 500                          # topo do vidro
LID0, LID1 = 503, 509              # MDF 6 sobre EPDM 3
T_X0, T_X1, R_X0, R_X1 = 1, 179, 180, 799      # tampas T e R (x externo)
# unidade (de baixo para cima)
Z_DUCT1 = 238.0                    # topo do duto (flange de cima)
FAN_T, Z_FAN1 = 38.0, 276.0
Z_GAV0, GAV_H = 282.0, 216.0       # fundo da gaveta e altura total (com alca)
GAV_OUT, GAV_IN = 46.0, 44.4       # meia largura externa/interna
Z_SIL0, Z_SIL1 = Z_GAV0 + 2.5, Z_GAV0 + 142.0           # silica
Z_BAND0, Z_BAND1, Z_RIM1 = Z_GAV0 + 150, Z_GAV0 + 184, Z_GAV0 + 190   # frestas de entrada e aro
CAP_L, CAP_T, CAP_HANDLE = 120.0, 3.0, 12.0


class V:
    """Vista: converte mm reais em mm de folha (ox, oy = origem; sc = escala)."""

    def __init__(self, ax, ox, oy, sc):
        self.ax, self.ox, self.oy, self.sc = ax, ox, oy, sc

    def X(self, x): return self.ox + x * self.sc
    def Y(self, y): return self.oy + y * self.sc

    def rect(self, x0, y0, x1, y1, fc="white", ec="k", lw=0.45, hatch=None, ls="-", z=2):
        self.ax.add_patch(Rectangle((self.X(x0), self.Y(y0)), (x1 - x0) * self.sc,
                                    (y1 - y0) * self.sc, fc=fc, ec=ec, lw=lw,
                                    hatch=hatch, ls=ls, zorder=z))

    def poly(self, pts, fc="white", ec="k", lw=0.45, hatch=None, z=2):
        self.ax.add_patch(Polygon([(self.X(x), self.Y(y)) for x, y in pts], closed=True, fc=fc, ec=ec,
                                  lw=lw, hatch=hatch, zorder=z))

    def circ(self, cx, cy, r, fc="white", ec="k", lw=0.45, hatch=None, ls="-", z=2):
        self.ax.add_patch(Circle((self.X(cx), self.Y(cy)), r * self.sc, fc=fc, ec=ec,
                                 lw=lw, hatch=hatch, ls=ls, zorder=z))

    def line(self, pts, lw=0.45, ls="-", c="k", z=4):
        self.ax.plot([self.X(p[0]) for p in pts], [self.Y(p[1]) for p in pts],
                     lw=lw, ls=ls, c=c, zorder=z, solid_capstyle="butt")

    def arrow(self, pts, ls="-", lw=0.8, z=6):
        xs = [self.X(p[0]) for p in pts]
        ys = [self.Y(p[1]) for p in pts]
        if len(pts) > 2:
            self.ax.plot(xs[:-1], ys[:-1], lw=lw, ls=ls, c="k", zorder=z)
        self.ax.annotate("", xy=(xs[-1], ys[-1]), xytext=(xs[-2], ys[-2]), zorder=z,
                         arrowprops=dict(arrowstyle="-|>", lw=lw, ls=ls, color="k",
                                         mutation_scale=5, shrinkA=0, shrinkB=0))

    def t(self, x, y, s, size=5, ha="center", va="center", rot=0, z=8, **kw):
        self.ax.text(self.X(x), self.Y(y), s, fontsize=size, ha=ha, va=va, rotation=rot,
                     zorder=z, **kw)

    def bal(self, tx, ty, dx, dy, n):
        """Balao numerado ligado ao ponto (tx,ty) real; deslocamento (dx,dy) em mm de folha."""
        px, py = self.X(tx), self.Y(ty)
        bx, by = px + dx, py + dy
        self.ax.plot([px, bx], [py, by], lw=0.3, c="k", zorder=9)
        self.ax.plot([px], [py], marker="o", ms=1.2, c="k", zorder=9)
        self.ax.add_patch(Circle((bx, by), 2.5, fc="white", ec="k", lw=0.5, zorder=10))
        self.ax.text(bx, by, str(n), fontsize=5.5, ha="center", va="center", zorder=11)

    def hdim(self, x0, x1, y, off, txt, size=5):
        ax = self.ax
        a, b, ys = self.X(x0), self.X(x1), self.Y(y)
        yl = ys + off
        sg = 1 if off > 0 else -1
        for xx in (a, b):
            ax.plot([xx, xx], [ys + sg * 0.8, yl + sg * 1.2], lw=0.3, c="k", zorder=7)
        ax.annotate("", xy=(b, yl), xytext=(a, yl), zorder=7,
                    arrowprops=dict(arrowstyle="<|-|>", lw=0.35, color="k",
                                    mutation_scale=3.5, shrinkA=0, shrinkB=0))
        ax.text((a + b) / 2, yl + sg * 0.5, txt, fontsize=size, ha="center",
                va="bottom" if sg > 0 else "top", zorder=8)

    def vdim(self, z0, z1, x, off, txt, size=5):
        ax = self.ax
        a, b, xs = self.Y(z0), self.Y(z1), self.X(x)
        xl = xs + off
        sg = 1 if off > 0 else -1
        for yy in (a, b):
            ax.plot([xs + sg * 0.8, xl + sg * 1.2], [yy, yy], lw=0.3, c="k", zorder=7)
        ax.annotate("", xy=(xl, b), xytext=(xl, a), zorder=7,
                    arrowprops=dict(arrowstyle="<|-|>", lw=0.35, color="k",
                                    mutation_scale=3.5, shrinkA=0, shrinkB=0))
        ax.text(xl + sg * 0.5, (a + b) / 2, txt, fontsize=size, rotation=90,
                ha="left" if sg > 0 else "right", va="center", zorder=8)


# ---------------- folha base ----------------
def new_sheet(title, folha, escala):
    fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((5, 5), 410, 287, fc="none", ec="k", lw=0.9))
    ax.text(10, 288, title, fontsize=11, fontweight="bold", va="center")
    x0, y0 = 232, 8
    ax.add_patch(Rectangle((x0, y0), 180, 19, fc="white", ec="k", lw=0.7))
    ax.plot([x0, x0 + 180], [y0 + 9.5, y0 + 9.5], lw=0.4, c="k")
    ax.plot([x0 + 110, x0 + 110], [y0, y0 + 9.5], lw=0.4, c="k")
    ax.text(x0 + 3, y0 + 14, "FILAMENT VAULT 120 - armazenamento seco de filamento (UR alvo ~20%)", fontsize=6.5, va="center")
    ax.text(x0 + 3, y0 + 4.7, f"{folha}   Esc. {escala}   Cotas em mm", fontsize=6, va="center")
    ax.text(x0 + 113, y0 + 4.7, "Rev. C - 30/11/2026 - PARA VALIDACAO", fontsize=6, va="center")
    return fig, ax


# ---------------- unidade: duto + cooler + adaptador + gaveta + tampa ----------------
def draw_unit(v, hc=CX, cap_lift=0.0, gav_lift=0.0):
    """Corte pelo eixo da unidade (quadrada: serve para o plano x-z e y-z)."""
    # duto: aba de baixo 130, parede 2, saia a 45 graus e aba de cima 114
    v.rect(hc - 65, Z_PLATE, hc - 43, Z_PLATE + 3, fc="#d8d8d8", lw=0.4)
    v.rect(hc + 43, Z_PLATE, hc + 65, Z_PLATE + 3, fc="#d8d8d8", lw=0.4)
    v.rect(hc - 45, Z_PLATE + 3, hc - 43, Z_DUCT1 - 14, fc="#d8d8d8", lw=0.4)
    v.rect(hc + 43, Z_PLATE + 3, hc + 45, Z_DUCT1 - 14, fc="#d8d8d8", lw=0.4)
    v.poly([(hc - 45, Z_DUCT1 - 14), (hc - 43, Z_DUCT1 - 14), (hc - 43, Z_DUCT1 - 3), (hc - 57, Z_DUCT1 - 3)], fc="#d8d8d8", lw=0.4)
    v.poly([(hc + 45, Z_DUCT1 - 14), (hc + 43, Z_DUCT1 - 14), (hc + 43, Z_DUCT1 - 3), (hc + 57, Z_DUCT1 - 3)], fc="#d8d8d8", lw=0.4)
    v.rect(hc - 57, Z_DUCT1 - 3, hc - 43, Z_DUCT1, fc="#d8d8d8", lw=0.4)
    v.rect(hc + 43, Z_DUCT1 - 3, hc + 57, Z_DUCT1, fc="#d8d8d8", lw=0.4)
    # cooler 92 x 92 x 38
    v.rect(hc - 46, Z_DUCT1, hc + 46, Z_FAN1, fc="#ececec", lw=0.5)
    v.rect(hc - 20, Z_DUCT1 + 8, hc + 20, Z_FAN1 - 8, fc="#9a9a9a", lw=0.3)
    # adaptador: base 114, ressalto, luva quadrada ID 94
    v.rect(hc - 57, Z_FAN1, hc - 43, Z_FAN1 + 3, fc="white", hatch="xxxx", lw=0.4)
    v.rect(hc + 43, Z_FAN1, hc + 57, Z_FAN1 + 3, fc="white", hatch="xxxx", lw=0.4)
    v.rect(hc - 48.6, Z_FAN1 + 3, hc - 44, Z_FAN1 + 6, fc="white", hatch="xxxx", lw=0.4)
    v.rect(hc + 44, Z_FAN1 + 3, hc + 48.6, Z_FAN1 + 6, fc="white", hatch="xxxx", lw=0.4)
    v.rect(hc - 48.6, Z_FAN1 + 6, hc - 47, Z_FAN1 + 26, fc="white", hatch="xxxx", lw=0.4)
    v.rect(hc + 47, Z_FAN1 + 6, hc + 48.6, Z_FAN1 + 26, fc="white", hatch="xxxx", lw=0.4)
    # gaveta (pode estar erguida)
    z0 = Z_GAV0 + gav_lift
    v.rect(hc - GAV_IN, z0 + 2.5, hc + GAV_IN, z0 + 142.0, fc="white", hatch="....", lw=0.2, z=2)      # silica
    v.rect(hc - GAV_IN, z0, hc + GAV_IN, z0 + 2.5, fc="#9a9a9a", lw=0.3, z=3)                           # grelha do fundo
    for s in (-1, 1):
        xa, xb = (hc - GAV_OUT, hc - GAV_IN) if s < 0 else (hc + GAV_IN, hc + GAV_OUT)
        v.rect(xa, z0, xb, z0 + 150, fc="k", lw=0.1, z=3)                                                 # parede
        v.rect(xa, z0 + 150, xb, z0 + 184, fc="white", hatch="////", lw=0.3, z=3)                       # frestas
        v.rect(xa, z0 + 184, xb, z0 + 190, fc="k", lw=0.1, z=3)                                          # aro
        pa, pb = (hc - GAV_IN, hc - GAV_IN + 2.4) if s < 0 else (hc + GAV_IN - 2.4, hc + GAV_IN)
        v.rect(pa, z0 + 150, pb, z0 + 190, fc="#6a6a6a", lw=0.2, z=3)                                    # reforco
        v.line([(hc + s * 44, z0 + 190), (hc + s * 23, z0 + 211)], lw=1.3, z=4)                          # haste da alca a 45 graus
    v.rect(hc - 25, z0 + 211, hc + 25, z0 + 216, fc="#6a6a6a", lw=0.4, z=4)                              # barra da alca
    # tampa da gaveta: flange 120 + alca; EPDM por baixo
    zc = LID1 + cap_lift
    v.rect(hc - CAP_L / 2, zc, hc + CAP_L / 2, zc + 1.0, fc="k", lw=0.1, z=5)
    v.rect(hc - CAP_L / 2, zc + 1.0, hc + CAP_L / 2, zc + CAP_T, fc="white", hatch="xxxx", lw=0.4, z=5)
    v.rect(hc - 35, zc + CAP_T, hc + 35, zc + CAP_T + CAP_HANDLE, fc="white", hatch="xxxx", lw=0.4, z=5)


def draw_zone(v, cap_lift=0.0, gav_lift=0.0, x_end=190):
    """Corte x-z da zona tecnica (plano y = 150): vidro, piso, pe, unidade e tampa T."""
    v.rect(0, 0, G, RIM, fc="white", hatch="\\\\\\\\", lw=0.4)
    v.rect(0, 0, x_end + 40, GB, fc="white", hatch="\\\\\\\\", lw=0.4)
    v.rect(180.5 - 12, GB, 180.5 + 12, Z_PLEN, fc="white", hatch="xxxx", lw=0.4)
    v.rect(8.5, Z_PLEN, 51.5, Z_PLATE, fc="#9a9a9a", lw=0.3)
    v.rect(131.5, Z_PLEN, x_end + 40, Z_PLATE, fc="#9a9a9a", lw=0.3)
    draw_unit(v, hc=CX, cap_lift=cap_lift, gav_lift=gav_lift)
    v.rect(0, RIM, G, LID0, fc="k", lw=0.1)
    v.rect(T_X0, LID0, CX - 50, LID1, fc="#b5b5b5", lw=0.4)
    v.rect(CX + 50, LID0, T_X1, LID1, fc="#b5b5b5", lw=0.4)


# ---------------- FOLHA 1: arranjo geral ----------------
def plan_view(ax):
    P = V(ax, 20, 200, 0.25)
    P.rect(0, 0, L, W, fc="white", hatch="\\\\\\\\", lw=0.5)
    P.rect(G, G, L - G, W - G, fc="white", lw=0.5, z=2)
    P.rect(G, G, L - G, G + TRAVA_W, fc="white", hatch="////", lw=0.3, z=3)
    P.rect(G, W - G - TRAVA_W, L - G, W - G, fc="white", hatch="////", lw=0.3, z=3)
    for i, cx in enumerate(TX):
        P.circ(cx, CY, R_ROLL, fc="#dcdcdc", lw=0.5, z=4)
        P.circ(cx, CY, R_HUB, fc="white", lw=0.4, z=5)
        P.t(cx, CY - 62, f"TORRE {i + 1}", size=5, z=8)
        P.t(cx, CY - 72, "5 rolos", size=4.5, z=8)
    P.rect(T_X0, 1, T_X1, 299, fc="#f2f2f2", lw=0.8, z=6)
    P.line([(R_X0 - 0.5, 1), (R_X0 - 0.5, 299)], lw=0.5, ls=(0, (6, 2, 1, 2)), z=7)
    ax.text(P.X(R_X0) + 3, P.Y(W - 4), "TAMPA R removida nesta vista", fontsize=4.5, va="top", zorder=12,
            bbox=dict(fc="white", ec="none", pad=0.6))
    P.rect(CX - 50, CY - 50, CX + 50, CY + 50, fc="white", lw=0.5, ls=(0, (3, 2)), z=7)
    P.rect(CX - 60, CY - 60, CX + 60, CY + 60, fc="white", lw=0.7, z=8)
    P.rect(CX - 35, CY - 7, CX + 35, CY + 7, fc="white", hatch="xxxx", lw=0.4, z=9)
    P.t(CX, CY + 30, "TAMPA DA GAVETA", size=4.4, z=10)
    P.t(CX, CY - 28, "120 x 120", size=4.4, z=10)
    P.rect(30, 25, 144, 76, fc="white", lw=0.6, z=7)
    P.t(87, 50, "SONOFF TH16", size=4.5, z=9)
    P.rect(35, 225, 135, 285, fc="white", lw=0.6, z=7)
    P.t(85, 255, "CAIXA E (ESP8266)", size=4.2, z=9)
    P.circ(156, 226, 10, fc="white", lw=0.6, z=7)
    P.line([(156, 226), (156, 272), (700, 272)], lw=0.5, ls=(0, (6, 2, 1, 2)), z=5)
    P.rect(690, 264, 710, 280, fc="white", lw=0.6, z=6)
    P.t(700, 256, "sensor", size=4.5, z=9)
    P.line([(144, 50), (156, 50), (156, 216)], lw=0.5, ls=(0, (6, 2, 1, 2)), z=7)
    P.hdim(0, L, W, 3.5, "800")
    P.hdim(T_X0, T_X1, W, 8.5, "T 178")
    P.hdim(R_X0, R_X1, W, 8.5, "R 619")
    P.vdim(0, W, 0, -4, "300")
    P.vdim(G + TRAVA_W, W - G - TRAVA_W, L, 4, "215 abertura livre")
    P.hdim(G, 179.5, 0, -3.5, "172 zona tec.")
    P.hdim(179.5, 787.5, 0, -3.5, "3 x 204 = 612 (torres Ø200)")
    P.bal(2, 60, -10, 0, 1)
    P.bal(450, 24, -5, -0.5, 2)
    P.bal(120, 275, 10, 10, 13)
    P.bal(60, 40, -9, -6, 14)
    P.bal(156, 216, 10, -12, 16)
    P.bal(700, 272, 8, 8, 15)
    P.bal(CX - 58, CY + 30, -7, 4, 12)
    P.bal(786, 275, 5, 4, 17) if False else None
    ax.text(20, 191.2, "PLANTA (sem a tampa R)  -  esc. 1:4", fontsize=7, fontweight="bold")
    ax.text(112, 191.2, "traco-ponto = cabos ocultos sob a tampa", fontsize=5)


def section_front(ax):
    A = V(ax, 20, 48, 0.25)
    A.rect(0, 0, L, GB, fc="white", hatch="\\\\\\\\", lw=0.4)
    A.rect(0, 0, G, RIM, fc="white", hatch="\\\\\\\\", lw=0.4)
    A.rect(L - G, 0, L, RIM, fc="white", hatch="\\\\\\\\", lw=0.4)
    # piso de MDF com janela e furos; pes cortados no eixo
    segs = [(8.5, CX - 40), (CX + 40, TX[0] - 30), (TX[0] + 30, TX[1] - 30), (TX[1] + 30, TX[2] - 30), (TX[2] + 30, 791.5)]
    for a, b in segs:
        A.rect(a, Z_PLEN, b, Z_PLATE, fc="#9a9a9a", lw=0.3)
    for fx in (180.5, 382.5, 586.5):
        A.rect(fx - 12, GB, fx + 12, Z_PLEN, fc="white", hatch="xxxx", lw=0.3)
    A.t(500, 26, "PLENUM 40 mm (ar seco)", size=4.5)
    for cx in TX:
        for i in range(NR):
            z0 = Z_PLATE + i * (ROLL + SPC)
            A.rect(cx - R_ROLL, z0, cx + R_ROLL, z0 + ROLL, fc="#dcdcdc", lw=0.4)
            if i < NR - 1:
                A.rect(cx - 100, z0 + ROLL, cx - 94, z0 + ROLL + SPC, fc="k", lw=0.1, z=3); A.rect(cx + 94, z0 + ROLL, cx + 100, z0 + ROLL + SPC, fc="k", lw=0.1, z=3)
        A.rect(cx - R_HUB, Z_PLATE, cx + R_HUB, STACK_TOP, fc="white", lw=0.35, ls=(0, (3, 2)), z=3)
        A.arrow([(cx, Z_PLATE + 4), (cx, STACK_TOP + 14)], lw=0.9, z=6)
    draw_unit(A, hc=CX)
    A.rect(T_X0, LID0, CX - 50, LID1, fc="#b5b5b5", lw=0.4)
    A.rect(CX + 50, LID0, T_X1, LID1, fc="#b5b5b5", lw=0.4)
    A.rect(R_X0, LID0, R_X1, LID1, fc="#b5b5b5", lw=0.4)
    A.rect(0, RIM, G, LID0, fc="k", lw=0.1)
    A.rect(L - G, RIM, L, LID0, fc="k", lw=0.1)
    A.rect(T_X1 - 3, RIM, T_X1 + 3, LID0, fc="k", lw=0.1)
    A.line([(G, RIM - 6), (L - G, RIM - 6)], lw=0.3, ls=(0, (4, 2)))
    A.rect(690, 242, 710, 258, fc="white", lw=0.5, ls=(0, (3, 2)), z=7)
    # ar umido volta pelo topo e entra pelas frestas da gaveta; ar seco desce pelo duto
    A.arrow([(720, 480), (CX + 55, 480), (CX + 55, 452), (CX + 47, 452)], ls=(0, (4, 2)), lw=0.9)
    A.arrow([(CX, Z_DUCT1 - 6), (CX, Z_PLATE + 4), (CX, 26), (CX + 190, 26)], lw=0.9)
    A.hdim(0, L, 0, -4.5, "800")
    A.hdim(TX[0], TX[1], 0, -9.5, "204")
    A.hdim(TX[1], TX[2], 0, -9.5, "204")
    A.vdim(0, RIM, L, 4.5, "500")
    A.vdim(GB, Z_PLEN, L, 10, "40")
    A.vdim(Z_PLEN, Z_PLATE, L, 10, "6")
    A.vdim(Z_PLATE, STACK_TOP, L, 10, "341")
    A.vdim(STACK_TOP, RIM, L, 10, "107")
    A.bal(3, 250, 7, 6, 1)
    A.bal(CX + 20, LID1, -2, 8, 3)
    A.bal(500, LID1, 0, 8, 4)
    A.bal(L - 3, 501, -4, 9, 5)
    A.bal(TX[1] - 60, 250, -8, 0, 6)
    A.bal(TX[0] + 97, Z_PLATE + ROLL + 2, 7, 8, 7)
    A.bal(236, Z_PLATE, 0, 6, 8)
    A.bal(600, 22, 0, -4, 9)
    A.bal(CX + 40, 380, 14, 2, 10)
    A.bal(CX + 46, Z_DUCT1 + 20, 12, 4, 11)
    A.bal(CX + 60, LID1 + 6, 8, 6, 12)
    A.bal(CX + 45, 140, 12, 2, 17)
    A.bal(700, 250, 8, -4, 15)
    A.ax.text(20, 33.5, "CORTE A-A (plano y = 150, olhando para tras)  -  esc. 1:4", fontsize=7, fontweight="bold")
    A.ax.text(20, 29.5, "linha cheia = ar seco     linha tracejada = ar umido     traco-ponto = cabos ocultos", fontsize=5)


def section_side(ax):
    B = V(ax, 252, 48, 0.25)
    B.rect(0, 0, W, GB, fc="white", hatch="\\\\\\\\", lw=0.4)
    B.rect(0, 0, G, RIM, fc="white", hatch="\\\\\\\\", lw=0.4)
    B.rect(W - G, 0, W, RIM, fc="white", hatch="\\\\\\\\", lw=0.4)
    B.rect(G, RIM - 6, G + TRAVA_W, RIM, fc="white", hatch="////", lw=0.3)
    B.rect(W - G - TRAVA_W, RIM - 6, W - G, RIM, fc="white", hatch="////", lw=0.3)
    B.rect(0, RIM, G + TRAVA_W, LID0, fc="k", lw=0.1)
    B.rect(W - G - TRAVA_W, RIM, W, LID0, fc="k", lw=0.1)
    B.rect(8.5, Z_PLEN, CY - 40, Z_PLATE, fc="#9a9a9a", lw=0.3)
    B.rect(CY + 40, Z_PLEN, 291.5, Z_PLATE, fc="#9a9a9a", lw=0.3)
    B.rect(50, Z_PLATE, 250, STACK_TOP, fc="none", lw=0.35, ls=(0, (4, 2)), z=3)
    B.t(76, 300, "torre 1", size=4.2); B.t(76, 280, "(ao fundo)", size=4.2)
    draw_unit(B, hc=CY)
    B.rect(1, LID0, CY - 50, LID1, fc="#b5b5b5", lw=0.4)
    B.rect(CY + 50, LID0, 299, LID1, fc="#b5b5b5", lw=0.4)
    B.rect(24, LID1, 75, LID1 + 32, fc="white", lw=0.6)
    B.t(50, LID1 + 16, "TH16", size=4.2)
    B.rect(224, LID1, 284, LID1 + 40, fc="white", lw=0.6)
    B.t(254, LID1 + 20, "CAIXA E", size=4.2)
    B.hdim(0, W, 0, -4.5, "300")
    B.hdim(50, 250, STACK_TOP, 4.5, "Ø200")
    B.vdim(0, RIM, W, 4.5, "500")
    B.bal(G + 20, RIM - 3, 3, -9, 2)
    B.bal(254, LID1 + 38, 3, 6, 13)
    B.bal(50, LID1 + 28, 3, 6, 14)
    B.bal(CY - 45, 330, -9, 5, 10)
    B.bal(CY - 46, Z_DUCT1 + 20, -7, 4, 11)
    B.bal(CY + 8, 160, 10, 5, 17)
    B.t(28, 180, "faixa", size=4.2); B.t(28, 168, "44 mm", size=4.2); B.t(28, 156, "(a medir)", size=4.2)
    ax.text(252, 33.5, "CORTE B-B (plano x = 91,5, olhando para a esq.)", fontsize=7, fontweight="bold")
    ax.text(252, 29.5, "esc. 1:4", fontsize=5.5)


LEGEND = [
    "1  Aquario de vidro 800 x 300 x 500 (vao interno 785 x 285)",
    "2  Trava de vidro nas bordas longas (6 mm; largura a medir)",
    "3  Tampa T fixa, MDF 6 mm, 178 x 298 (abertura 100 x 100)",
    "4  Tampa R removivel, MDF 6 mm, 619 x 298",
    "5  Vedacao EPDM 5 x 3 mm (aro e juncao T/R)",
    "6  Torre de 5 rolos deitados Ø200 x 65 (3 torres = 15)",
    "7  Anel de borda impresso Ø200 x 4, 6 ranhuras (12 un.)",
    "8  Piso: MDF 6 mm, 783 x 283, furos Ø60 e janela 80 x 80",
    "9  Plenum 40 mm (ar seco) sobre 17 pes impressos",
    "10 Gaveta de silica 92 x 92 x 216 (~0,8 kg, silica laranja)",
    "11 Cooler Delta 92 x 92 x 38 + adaptador impresso",
    "12 Tampa da gaveta: flange 120 x 120 com EPDM",
    "13 Caixa E: NodeMCU ESP8266 (PWM + tacometro)",
    "14 Sonoff TH16 (220 V, fora do aquario)",
    "15 Sensor Si7021 (cabo do TH16) na faixa traseira",
    "16 Passa-cabos Ø20 na tampa T (cooler + sensor)",
    "17 Duto quadrado impresso, 186 mm (aba 130 no MDF)",
]
NOTES = [
    "NOTAS",
    "1. Cotas em mm. Hachura de vidro = corte;",
    "   xxxx = peca impressa (PLA); .... = silica.",
    "2. Fluxo: ar umido do topo -> frestas da gaveta ->",
    "   silica -> cooler -> duto -> plenum -> torres.",
    "3. A troca da silica NAO abre o aquario: so' a",
    "   tampa da gaveta (item 12); veja a folha 2.",
    "4. Rolos saem pela abertura de 215 mm (tampa R",
    "   fora). Torres a 204 mm: folga de 4 mm ->",
    "   OD real dos rolos <= 201.",
    "5. A MEDIR: largura da trava, OD dos rolos,",
    "   altura interna real, tamanho externo ok (800x300).",
    "6. 15 rolos com espacadores; 107 mm de ar",
    "   livre acima das torres (retorno).",
]


def sheet1(pdf):
    fig, ax = new_sheet("FILAMENT VAULT 120 - FOLHA 1/4 - ARRANJO GERAL", "Folha 1/4", "1:4")
    plan_view(ax)
    section_front(ax)
    section_side(ax)
    ax.text(250, 281, "LEGENDA", fontsize=7, fontweight="bold")
    for i, line in enumerate(LEGEND):
        ax.text(250, 275 - i * 4.6, line, fontsize=5.4, va="center")
    for i, line in enumerate(NOTES):
        ax.text(342, 192 - i * 4.0, line, fontsize=5.0 if i else 6.5, fontweight="bold" if i == 0 else None, va="center")
    pdf.savefig(fig); fig.savefig(os.path.join(OUT, "vault120_folha1.png"), dpi=110)
    plt.close(fig)


# ---------------- FOLHA 2: zona tecnica e troca da silica ----------------
def sheet2(pdf):
    fig, ax = new_sheet("FILAMENT VAULT 120 - FOLHA 2/4 - ZONA TECNICA E TROCA DA SILICA", "Folha 2/4", "1:2,5 / 1:2 / 1:6")
    s = 0.4
    D = V(ax, 22, 34, s)
    draw_zone(D)
    D.line([(190 + 20, 0), (190 + 14, 60), (190 + 26, 120), (190 + 14, 180), (190 + 26, 240), (190 + 14, 300), (190 + 26, 360),
            (190 + 14, 420), (190 + 20, RIM)], lw=0.4, ls=(0, (6, 2, 1, 2)))
    D.t(CX, 26, "PLENUM 40", size=5)
    D.arrow([(CX + 55, 476), (CX + 55, 452), (CX + 47, 452)], ls=(0, (4, 2)), lw=0.9)
    D.arrow([(CX, Z_DUCT1 - 6), (CX, Z_PLATE + 4), (CX, 26), (CX + 90, 26)], lw=0.9)
    D.hdim(CX - 46, CX + 46, 0, -4, "92 (gaveta e cooler)")
    D.hdim(CX - 65, CX + 65, 0, -9, "130 (aba do duto)")
    D.hdim(G, 179.5, 0, -14, "172 (zona tecnica)")
    D.vdim(Z_PLATE, Z_DUCT1, 0, -5, "duto 186")
    D.vdim(Z_GAV0, Z_GAV0 + GAV_H, 0, -10, "gaveta 216")
    D.vdim(Z_SIL0, Z_SIL1, 0, -15, "silica 140 (~0,8 kg)")
    D.vdim(GB, Z_PLEN, 205, 5, "40")
    D.vdim(Z_DUCT1, Z_FAN1, 205, 11, "38")
    D.hdim(CX - 60, CX + 60, LID1 + 15, 3, "flange 120", 4.6)
    D.bal(CX + 20, 380, 18, 0, 10)
    D.bal(CX + 46, Z_DUCT1 + 20, 14, 0, 11)
    D.bal(CX + 60, LID1 + 6, 8, 6, 12)
    D.bal(CX + 45, 140, 14, 0, 17)
    D.bal(T_X1 - 2, (LID0 + LID1) / 2, 10, -9, 3)
    ax.text(14, 12, "CORTE A-A DA ZONA TECNICA (y = 150)  -  esc. 1:2,5", fontsize=7, fontweight="bold")

    T = V(ax, 135, 128, 0.5)
    T.rect(0, 0, 178, 298, fc="#f2f2f2", lw=0.8)
    T.rect(40.5, 99, 140.5, 199, fc="white", lw=0.8, ls=(0, (3, 2)), z=3)
    T.rect(30.5, 89, 150.5, 209, fc="white", lw=0.8, z=4)
    T.rect(55.5, 142, 125.5, 156, fc="white", hatch="xxxx", lw=0.4, z=5)
    T.t(90.5, 174, "TAMPA DA GAVETA", size=5, z=8); T.t(90.5, 124, "120 x 120", size=5, z=8)
    T.t(90.5, 216, "abertura 100 x 100 (tracejada)", size=4.2, z=8)
    T.rect(29, 24, 143, 75, fc="white", lw=0.6, z=4)
    T.t(86, 50, "SONOFF TH16 114 x 51", size=5, z=8)
    T.rect(34, 224, 134, 284, fc="white", lw=0.6, z=4)
    T.t(84, 262, "CAIXA E  100 x 60", size=5, z=8); T.t(84, 250, "NodeMCU ESP8266", size=5, z=8)
    T.circ(155, 225, 10, fc="white", lw=0.6, z=6)
    T.t(155, 248, "passa-cabos Ø20", size=4.2, z=8)
    T.line([(143, 50), (155, 50), (155, 215)], lw=0.5, ls=(0, (6, 2, 1, 2)), z=7)
    T.line([(134, 254), (150, 254), (150, 235)], lw=0.5, ls=(0, (6, 2, 1, 2)), z=7)
    T.hdim(0, 178, 298, 3.5, "178")
    T.vdim(0, 298, 0, -4, "298")
    T.hdim(0, 40.5, 99, -4, "40,5", 4.6)
    T.vdim(0, 99, 40.5, -4, "99", 4.6)
    T.bal(60, 50, -12, -4, 14)
    T.bal(60, 270, -10, 4, 13)
    T.bal(155, 235, 12, -6, 16)
    ax.text(135, 122, "PLANTA DA TAMPA T  -  esc. 1:2", fontsize=7, fontweight="bold")
    ax.text(135, 118, "origem = canto inferior esquerdo (frente); TH16 e caixa E ficam FORA do aquario.", fontsize=5)

    ax.text(244, 281, "TROCA DA SILICA - 3 PASSOS (o aquario nao e' aberto)", fontsize=7.5, fontweight="bold")
    steps = [("1  Erguer a tampa", "so' a tampa da gaveta", "(flange 120 com EPDM)", 60, 0),
             ("2  Icar a gaveta", "pela alca, na vertical", "(~1,0 kg com a silica)", 60, 130),
             ("3  Baixar a reserva", "e recolocar a tampa", "tempo total ~1 min", 60, 130)]
    sc = 0.14
    for i, (a, b, c, cl, gl) in enumerate(steps):
        sv = V(ax, 252 + i * 56, 196, sc)
        draw_zone(sv, cap_lift=cl, gav_lift=gl, x_end=150)
        ax.text(252 + i * 56, 192, a, fontsize=5.2, fontweight="bold", va="top")
        ax.text(252 + i * 56, 188.5, b, fontsize=4.8, va="top")
        ax.text(252 + i * 56, 185.5, c, fontsize=4.8, va="top")
        if i == 1:
            sv.arrow([(CX + 62, Z_GAV0 + 40), (CX + 62, Z_GAV0 + 130 + 40)])
        if i == 2:
            sv.arrow([(CX + 62, Z_GAV0 + 130 + 40), (CX + 62, Z_GAV0 + 40)])
    ax.text(244, 176, "COR E ESTADO DA SILICA (silica laranja, sem janela)", fontsize=7, fontweight="bold")
    txt = [
        "a) Com a gaveta erguida (EM PE), olhe a superficie da silica: ela satura primeiro em cima.",
        "b) Olhe o FUNDO pela grelha (frestas de 1,6 mm), com a gaveta acima da altura dos olhos ou",
        "   sobre um espelho: o fundo so' muda de cor quando a silica acabou -> hora de trocar.",
        "c) Confirme antes que voce distingue a laranja seca da saturada (contas num copo d'agua).",
        "d) Peso: a silica satura +10 a 20%; anote o peso da gaveta seca e troque ~+80 g.",
        "e) Aviso no Telegram: UR acima do alvo com o cooler a 100% por 30 min.",
    ]
    for i, l in enumerate(txt):
        ax.text(244, 169 - i * 4.2, l, fontsize=5.0, va="center")
    ax.text(244, 139, "REGENERAR E CUIDADOS", fontsize=7, fontweight="bold")
    reg = [
        "- Mantenha a gaveta em pe: o topo e' aberto (as contas saem se tombar).",
        "- Esvazie a silica numa assadeira (so' a silica vai ao forno: 120 C ou o limite da embalagem,",
        "  2-3 h em camada fina; o PLA amolece perto de 55 C e NAO vai ao forno). Esfrie em pote fechado.",
        "- Reencha ate o nivel de 140 mm (acima ficam as frestas de entrada de ar) e guarde como reserva.",
        "- Segure a gaveta so' pela alca; nao deixe silica nas frestas do alto.",
    ]
    for i, l in enumerate(reg):
        ax.text(244, 132 - i * 4.2, l, fontsize=5.0, va="center")
    ax.text(244, 106, "PONTOS A VALIDAR NESTA FOLHA", fontsize=7, fontweight="bold")
    qs = [
        "1. Abertura 100 x 100 na tampa T (laser): a sua mao alcanca a alca, 4 mm abaixo da tampa?",
        "2. Tampa T (178 mm) termina antes da torre 1: o rolo de cima sai pela tampa R.",
        "3. TH16 e caixa E sobre a tampa T, fora do vidro; so' os cabos descem pelo furo Ø20.",
        "4. Sensor na faixa traseira, longe da entrada da gaveta (UR 'real' da caixa).",
        "5. Duto 186 mm, aba 130 presa no MDF com 4 parafusos; flange do cooler com 4 parafusos nos cantos.",
    ]
    for i, l in enumerate(qs):
        ax.text(244, 99 - i * 4.2, l, fontsize=5.0, va="center")
    pdf.savefig(fig); fig.savefig(os.path.join(OUT, "vault120_folha2.png"), dpi=110)
    plt.close(fig)


# ---------------- FOLHA 3: eletrica, lista de pecas ----------------
def box(ax, x, y, w, h, txt, size=5.5, ls="-", lw=0.7, fc="white", bold=False):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec="k", lw=lw, ls=ls, zorder=3))
    ax.text(x + w / 2, y + h / 2, txt, fontsize=size, ha="center", va="center", zorder=5,
            fontweight="bold" if bold else None)


def wire(ax, pts, ls="-", lw=0.8, arrow=False, label=None, lpos=None, size=4.8):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    if arrow:
        ax.plot(xs[:-1], ys[:-1], lw=lw, ls=ls, c="k", zorder=2)
        ax.annotate("", xy=pts[-1], xytext=pts[-2], zorder=2,
                    arrowprops=dict(arrowstyle="-|>", lw=lw, ls=ls, color="k", mutation_scale=5, shrinkA=0, shrinkB=0))
    else:
        ax.plot(xs, ys, lw=lw, ls=ls, c="k", zorder=2)
    if label:
        ax.text(lpos[0], lpos[1], label, fontsize=size, ha="center", va="bottom", zorder=6,
                bbox=dict(fc="white", ec="none", pad=0.4))


def sheet3(pdf):
    fig, ax = new_sheet("FILAMENT VAULT 120 - FOLHA 3/4 - ELETRICA, LISTA DE PECAS E PENDENCIAS", "Folha 3/4", "s/ escala")
    ax.text(12, 280, "ESQUEMA DE LIGACAO", fontsize=7.5, fontweight="bold")
    DASH = (0, (4, 2)); DP = (0, (6, 2, 1, 2))
    box(ax, 12, 236, 36, 16, "Regua\n127/220 V", bold=True)
    box(ax, 66, 262, 52, 14, "Fonte Flex 12 V 3,33 A")
    box(ax, 66, 240, 52, 14, "Carregador USB 5 V")
    box(ax, 66, 206, 52, 18, "Sonoff TH16 (14)\nrele sem uso na fase 1", size=5)
    wire(ax, [(48, 244), (57, 244)])
    wire(ax, [(57, 269), (57, 215)])
    for yy in (269, 247, 215):
        wire(ax, [(57, yy), (66, yy)], arrow=True)
    box(ax, 150, 258, 62, 22, "Cooler Delta\nAUB0912VH (11)")
    box(ax, 150, 224, 62, 24, "NodeMCU ESP8266\n(caixa E, 13)")
    box(ax, 150, 208, 62, 12, "Sensor Si7021 (15)", size=5.5)
    wire(ax, [(118, 274), (150, 274)], arrow=True, label="+12 V (fio vermelho)", lpos=(134, 274.6))
    wire(ax, [(118, 265), (150, 265)], arrow=True, label="GND (fio preto)", lpos=(134, 265.6))
    wire(ax, [(118, 247), (150, 247)], arrow=True, label="USB 5 V", lpos=(134, 247.6))
    wire(ax, [(150, 232), (138, 232), (138, 265)], ls=DP, lw=0.7)
    ax.text(136, 228, "GND comum", fontsize=4.6, ha="right", va="top")
    wire(ax, [(165, 248), (165, 258)], arrow=True)
    ax.text(163, 253, "D5 -> PWM (azul)", fontsize=4.8, ha="right", va="center")
    wire(ax, [(197, 258), (197, 248)], arrow=True)
    ax.text(199, 253, "TACH (amarelo) -> D6; pull-up 10 k a 3V3", fontsize=4.8, ha="left", va="center")
    wire(ax, [(150, 214), (118, 214)], arrow=True, label="cabo do sensor", lpos=(134, 214.6))
    box(ax, 150, 176, 62, 14, "Home Assistant", bold=True)
    box(ax, 66, 176, 52, 14, "Node-RED (histerese)")
    box(ax, 150, 150, 62, 12, "Telegram")
    wire(ax, [(212, 236), (226, 236), (226, 183), (212, 183)], ls=DASH, arrow=True)
    ax.text(228, 210, "Wi-Fi: ESPHome", fontsize=4.8, ha="left", va="center")
    wire(ax, [(92, 206), (92, 198), (181, 198), (181, 190)], ls=DASH, arrow=True)
    ax.text(136, 199, "Wi-Fi: Sonoff local", fontsize=4.8, ha="center", va="bottom")
    wire(ax, [(150, 183), (118, 183)], ls=DASH, arrow=True)
    wire(ax, [(181, 176), (181, 162)], ls=DASH, arrow=True)
    ax.text(12, 142, "Fluxo de controle: TH16 mede UR/T -> HA -> Node-RED calcula % -> ESPHome ajusta o PWM do cooler.", fontsize=5.3)
    ax.text(12, 137.5, "Liga >= 25% UR, desliga <= 18% (histerese), 30-100%. Sem comando do HA por 10 min: cooler em 40% (failsafe).", fontsize=5.3)
    ax.text(12, 133, "Alerta Telegram: tacometro 0 com cooler ligado; ou UR acima do alvo com cooler a 100% por 30 min (silica saturada).", fontsize=5.3)
    ax.text(12, 128.5, "Linhas: cheia = fio eletrico; tracejada = Wi-Fi; traco-ponto = GND comum. Tomada: so regua, fonte e TH16 (220 V).", fontsize=5.3)
    ax.text(12, 124, "ESP8266: PWM de 25 kHz a confirmar no ESPHome (esp8266_pwm); se instavel, testar frequencia menor e o ruido.", fontsize=5.3)

    ax.text(12, 113, "PENDENCIAS DE MEDIDA / DECISAO", fontsize=7.5, fontweight="bold")
    pend = [
        "[ ] Largura real da trava do topo (muda a abertura livre de 215).",
        "[ ] Ø externo REAL dos rolos: torres a 204 mm aceitam OD <= 201.",
        "[ ] Confirmar que distingue a silica laranja seca da saturada.",
        "[ ] Tamanho da fonte Flex e do carregador USB (onde ficam).",
        "[ ] Cabo do sensor do TH16: comprimento (~1,2 m ate a faixa traseira).",
        "[ ] Orcamento do MDF: piso e tampas (espessura real da chapa).",
    ]
    for i, l in enumerate(pend):
        ax.text(12, 106 - i * 4.5, l, fontsize=5.3, va="center")
    ax.text(125, 113, "ETAPAS (valide cada uma antes da seguinte)", fontsize=7.5, fontweight="bold")
    etapas = [
        "1. Pedir o piso de MDF; depois as tampas (com o laser).",
        "2. Imprimir o adaptador e testar o encaixe do cooler (RPM, ruido).",
        "3. Imprimir tampa e gaveta; encaixar na luva; teste de alcance da alca.",
        "4. Imprimir duto e pes; montar fora do aquario com o piso.",
        "5. Montar no aquario com 1 torre de 5 rolos; vedar; medir UR por 48 h.",
        "6. ESPHome + Node-RED + alertas; depois as torres 2 e 3.",
    ]
    for i, l in enumerate(etapas):
        ax.text(125, 106 - i * 4.5, l, fontsize=5.3, va="center")
    ax.text(12, 76, "RISCOS CONHECIDOS", fontsize=7.5, fontweight="bold")
    riscos = [
        "- UR de ~20% depende da vedacao das tampas: o teste das etapas 5 mostra se fica em 20% ou 25-30%.",
        "- MDF absorve umidade: sele todas as faces, bordas e furos com tinta e deixe curar/secar antes de montar.",
        "- PLA amolece ~55 C: a silica regenera fora, no forno; gaveta, adaptador e duto nao vao ao forno.",
    ]
    for i, l in enumerate(riscos):
        ax.text(12, 69.5 - i * 4.5, l, fontsize=5.3, va="center")

    ax.text(262, 281, "LISTA DE PECAS", fontsize=7.5, fontweight="bold")
    ax.plot([262, 410], [278, 278], lw=0.5, c="k")
    rows = [
        ("CASA (reaproveitado)", None),
        ("Cooler Delta AUB0912VH 12 V 0,6 A (4 fios)", "1"),
        ("NodeMCU ESP8266 V3 + soquetes", "1"),
        ("Sonoff TH16 + sensor Si7021", "1"),
        ("Fonte Flex 12 V 3,33 A / carregador USB", "1+1"),
        ("IMPRIMIR NA A1 (PLA)", None),
        ("Gaveta de silica (+1 reserva)", "1+1"),
        ("Tampa da gaveta", "1"),
        ("Adaptador do cooler (luva)", "1"),
        ("Duto 186 mm (aba 130)", "1"),
        ("Pes do piso Ø24 x 40 com aba", "17"),
        ("Aneis de borda Ø200 x 4 (entre rolos)", "12"),
        ("Caixa E + suporte do TH16", "1+1"),
        ("Clipes de cabo e do sensor", "~6"),
        ("COMPRAR", None),
        ("Silica gel LARANJA (2 gavetas)", "~1,6 kg"),
        ("MDF 6 mm: piso 783x283 (folha 4)", "1"),
        ("MDF 6 mm: tampas T 178x298 e R 619x298 (laser)", "2"),
        ("EPDM 5 x 3 mm autoadesivo (~3 m) + espuma", "1"),
        ("Parafusos autoatarraxantes ~4 x 50 (cooler)", "4"),
        ("Parafusos de madeira ~3,5 x 16 (aba no MDF)", "4"),
        ("Fita dupla-face (pes) e disco de EPDM 2 mm", "17"),
        ("Passa-cabos Ø20, resistor 10 k", "-"),
    ]
    y = 274
    for name, qtd in rows:
        if qtd is None:
            ax.text(262, y, name, fontsize=5.6, fontweight="bold", va="center")
            ax.plot([262, 410], [y - 1.9, y - 1.9], lw=0.3, c="k")
        else:
            ax.text(265, y, name, fontsize=5.2, va="center")
            ax.text(409, y, qtd, fontsize=5.2, va="center", ha="right")
        y -= 4.5
    pdf.savefig(fig); fig.savefig(os.path.join(OUT, "vault120_folha3.png"), dpi=110)
    plt.close(fig)


# ---------------- FOLHA 4: piso do plenum (MDF) ----------------
def sheet4(pdf):
    fig, ax = new_sheet("FILAMENT VAULT 120 - FOLHA 4/4 - PISO DO PLENUM (MDF 6 mm) E PES", "Folha 4/4", "1:3 / 1:1")
    P = V(ax, 22, 176, 1 / 3)
    PW, PH = 783, 283
    HX, HY = [271, 475, 679], 141.5
    CH = 12
    outline = [(CH, 0), (PW - CH, 0), (PW, CH), (PW, PH - CH), (PW - CH, PH), (CH, PH), (0, PH - CH), (0, CH)]
    P.poly(outline, fc="#f2f2f2", lw=0.9)
    feet = ([(x, y) for x in (30, 175, 374, 578, 753) for y in (60, 223)] + [(172, 141.5), (374, 141.5), (578, 141.5)]
            + [(30, 90), (30, 193), (136, 90), (136, 193)])
    for x, y in feet:
        P.circ(x, y, 12, fc="none", lw=0.4, ls=(0, (2, 1.5)), z=3)
    for x in HX:
        P.circ(x, HY, 100, fc="none", lw=0.35, ls=(0, (6, 2, 1, 2)), z=3)
    for x in HX:
        P.circ(x, HY, 30, fc="white", lw=0.9, z=4)
        P.line([(x - 40, HY), (x + 40, HY)], lw=0.3, ls=(0, (6, 2, 1, 2)), z=6)
        P.line([(x, HY - 40), (x, HY + 40)], lw=0.3, ls=(0, (6, 2, 1, 2)), z=6)
        P.t(x, HY + 14, "Ø60", size=5, z=9)
    P.rect(43, 101.5, 123, 181.5, fc="white", lw=0.9, z=4)
    P.t(83, 141.5, "80 x 80", size=5, z=9)
    P.rect(18, 76.5, 148, 206.5, fc="none", lw=0.5, ls=(0, (4, 2)), z=5)
    P.t(83, 215, "aba do duto 130 x 130", size=4.4, z=9)
    P.t(83, 232, "ZONA TECNICA", size=4.6, z=9)
    for (x, y) in [(23, 81.5), (143, 81.5), (23, 201.5), (143, 201.5)]:
        P.circ(x, y, 3, fc="none", lw=0.4, z=6)
    P.hdim(0, PW, PH, 3.5, "783")
    P.vdim(0, PH, 0, -4, "283")
    P.hdim(0, 271, 0, -4, "271")
    P.hdim(271, 475, 0, -9, "204")
    P.hdim(475, 679, 0, -9, "204")
    P.hdim(679, PW, 0, -4, "104")
    P.vdim(101.5, 181.5, 123, 5, "80", 4.6)
    ax.text(22, 150, "PLANTA DO PISO (MDF 6 mm)  -  esc. 1:3   (origem: canto inferior esquerdo; esquerda = zona tecnica)", fontsize=7, fontweight="bold")
    ax.text(22, 146, "tracejado fino = 17 pes (embaixo)   traco-ponto = base das torres Ø200   circulos pequenos = parafusos de madeira da aba do duto", fontsize=4.8)

    F = V(ax, 40, 70, 1.0)
    F.rect(0, -6, 62, 0, fc="white", hatch="\\\\\\\\", lw=0.4)
    F.rect(0, 0, 7.5, 70, fc="white", hatch="\\\\\\\\", lw=0.4)
    F.rect(24, 0, 48, 2, fc="k", lw=0.1)
    F.rect(30, 2, 42, FEET_H, fc="white", hatch="xxxx", lw=0.4)
    F.rect(8.5, FEET_H, 62, FEET_H + 6, fc="#d0d0d0", hatch="..", lw=0.5)
    F.rect(7.5, FEET_H, 9.1, FEET_H + 6, fc="k", lw=0.1)
    F.vdim(0, FEET_H, 62, 6, "40 plenum")
    F.vdim(FEET_H, FEET_H + 6, 62, 6, "6")
    F.hdim(30, 42, 0, -4, "Ø24")
    F.t(36, 20, "pe", size=5, bbox=dict(fc="white", ec="none", pad=0.4), z=9)
    F.t(3.7, 55, "vidro", size=4.4, rot=90, z=9, bbox=dict(fc="white", ec="none", pad=0.3))
    ax.text(40, 56, "CORTE DA BORDA E DO PE - esc. 1:1", fontsize=7, fontweight="bold")
    ax.text(40, 52.5, "fita EPDM autoadesiva 5 x 3 na borda da chapa (folga 1 mm ao vidro); aba Ø32 x 2 do pe colada", fontsize=4.8)
    ax.text(40, 49.5, "no vidro com fita dupla-face; disco de EPDM 2 mm no topo; a chapa so' apoia nos pes.", fontsize=4.8)

    x0 = 238
    ax.text(x0, 150, "PLANO DE CORTE - 1 CHAPA, 4 CORTES (A LASER)", fontsize=7.5, fontweight="bold")
    L1 = [
        "Material: MDF 6 mm (BP/melamina nas 2 faces, se houver; senao cru, a selar). Chapa unica.",
        "1. Chapa 783 x 283 mm (1 mm de folga por lado no vao medido de 785 x 285); cantos chanfrados 12 x 12.",
        "2. Tres furos Ø60 mm, centros em x = 271, 475 e 679 mm; y = 141,5 mm.",
        "3. Uma janela 80 x 80 mm (raio 5): x 43 a 123, y 101,5 a 181,5 mm (saida do cooler / duto).",
        "4. Chanfro 12 x 12 nos 4 cantos (cordao de silicone vertical do aquario).",
        "",
        "Selar: lixa 220, 2 demaos de tinta/verniz em 2 faces, bordas e paredes dos furos; curar varios dias.",
        "Pes: 17 pes impressos (Ø24 x 40, aba Ø32) nas posicoes tracejadas; 10 em y = 60 e 223",
        "(x = 30, 175, 374, 578, 753) + 3 no eixo (x = 172, 374, 578) + 4 sob a aba do duto (30|136 ; 90|193).",
        "Aba do duto: 4 furos-piloto Ø2,5 em (23 ; 81,5), (143 ; 81,5), (23 ; 201,5), (143 ; 201,5), feitos",
        "com o duto impresso como gabarito; fita de espuma por baixo da aba para vedar.",
        "Flecha estimada <= 1 mm com os pes nessas posicoes (MDF ~3 GPa; estimativa, nao testada).",
    ]
    for i, l in enumerate(L1):
        ax.text(x0, 143 - i * 4.3, l, fontsize=5.0, va="center")
    pdf.savefig(fig); fig.savefig(os.path.join(OUT, "vault120_folha4.png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    pdf_path = os.path.join(OUT, "vault120_desenho.pdf")
    with PdfPages(pdf_path) as pdf:
        sheet1(pdf)
        sheet2(pdf)
        sheet3(pdf)
        sheet4(pdf)
    print("ok", pdf_path)
