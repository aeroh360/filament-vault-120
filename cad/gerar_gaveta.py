"""Gaveta vertical de silica + adaptador do cooler + duto (Filament Vault 120). Medidas em mm.

Pilha (de baixo para cima), eixo comum no centro da janela 80x80 do piso:
  duto (flange 130 sobre o MDF) -> cooler 92x92x38 -> adaptador (luva quadrada) -> gaveta 92x92 -> tampa
A gaveta entra de cima pela abertura 100x100 da tampa T e se apoia na luva do adaptador; a tampa
(flange 120x120 com EPDM) fecha a abertura. O ar entra pelas frestas laterais no alto da gaveta,
atravessa a silica de cima para baixo e sai pela grelha do fundo para o cooler.
Parametros por ambiente: PLATE_TOP (topo do piso a partir do fundo externo; padrao 41).
Uso: python gerar_gaveta.py
"""
import os
import sys
import numpy as np
from shapely.geometry import Point, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import malha_stl as gb  # noqa: E402

STL_DIR = os.path.join(HERE, "..", "stl")
DES_DIR = os.path.join(HERE, "..", "desenhos")

PLATE_TOP = float(os.environ.get("PLATE_TOP", 41.0))
LID_UNDER = 503.0                    # face de baixo da tampa T (aro 500 + EPDM 3)
# ---- gaveta
G_OUT, G_WALL = 92.0, 1.6
G_IN = G_OUT - 2 * G_WALL            # 88,8
G_FLOOR = 2.5
G_H_BODY = 190.0                     # corpo (grelha do fundo ate o aro de cima)
G_SLOT_Z0, G_SLOT_Z1, G_RIM_Z0 = 150.0, 184.0, 184.0
SLIT, SLIT_PITCH = 1.6, 4.4          # fresta menor que as contas (2 a 5 mm)
SLOT_PITCH = 5.0
PAD_IN, PAD_Y = 2.4, 10.0            # reforco interno nas paredes onde nascem as hastes da alca
HANDLE_STEPS, BAR_T = 21, 5.0        # hastes inclinadas a 45 graus (sem suporte) e barra
G_TOTAL = G_H_BODY + HANDLE_STEPS + BAR_T + 1.0      # 217
# ---- adaptador
AD_FLANGE, AD_BASE, AD_LEDGE, AD_WALL_H = 114.0, 3.0, 3.0, 20.0
AD_ID, AD_WALL = 94.0, 1.6
AD_OPENING_D = 86.0                  # abertura redonda sobre a entrada do cooler
AD_LEDGE_D = 88.0
CLAMP = 53.0                         # parafusos que prendem o cooler entre adaptador e duto (fora do corpo do cooler)
CLAMP_D, CLAMP_PILOT = 4.5, 3.4
FAN_T = 38.0
# ---- duto
D_IN, D_OUT, D_WALL = 86.0, 90.0, 2.0
D_FOOT, D_FOOT_T, D_FOOT_HOLE = 130.0, 3.0, 4.2      # flange de baixo (parafusos de madeira no MDF)
D_FOOT_POS = 60.0
D_TOP_T, D_SKIRT = 3.0, 11
# ---- tampa
CAP_L, CAP_T = 120.0, 3.0
HANDLE_L, HANDLE_W, HANDLE_H = 70.0, 14.0, 12.0

Z_ADAPT_BASE_RELATIVE = FAN_T        # a base do adaptador assenta no topo do cooler
GAV_BOTTOM_ABOVE_DUTO = FAN_T + AD_BASE + AD_LEDGE   # 44
Z_DUTO_TOP = LID_UNDER - 4.0 - G_TOTAL - GAV_BOTTOM_ABOVE_DUTO
H_DUTO = Z_DUTO_TOP - PLATE_TOP


def C(r, cx=0.0, cy=0.0, n=48):
    return Point(cx, cy).buffer(r, n)


def sq(w, h=None, cx=0.0, cy=0.0):
    h = w if h is None else h
    return box(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


def malha(camadas):
    cascas = [gb.prisma(g, z0, z1) for g, z0, z1 in camadas if not g.is_empty]
    for i, t in enumerate(cascas):
        ruins, vol = gb.validar(t)
        if ruins or vol <= 0:
            print(f"  ATENCAO casca {i}: {ruins} arestas ruins, volume {vol:.1f}")
    return np.vstack(cascas)


def volume(camadas):
    return sum(g.area * (z1 - z0) for g, z0, z1 in camadas) / 1000.0


def gaveta():
    anel = sq(G_OUT).difference(sq(G_IN))
    f = G_OUT / 2 - G_WALL / 2
    # fundo com frestas (duas metades por coluna, costela central)
    xs = [-40.0 + SLIT_PITCH * k for k in range(19)]
    frestas = unary_union([box(x - SLIT / 2, y0, x + SLIT / 2, y1) for x in xs for y0, y1 in ((-40, -2), (2, 40))])
    piso = sq(G_IN).difference(frestas)
    # reforcos (almofadas) nas paredes x = +-46
    pads = unary_union([box(sx * (G_IN / 2) - (PAD_IN if sx > 0 else 0) - (0 if sx > 0 else -PAD_IN) * 0, -PAD_Y, sx * (G_IN / 2), PAD_Y)
                        if False else
                        (box(G_IN / 2 - PAD_IN, -PAD_Y, G_IN / 2, PAD_Y) if sx > 0 else box(-G_IN / 2, -PAD_Y, -G_IN / 2 + PAD_IN, PAD_Y))
                        for sx in (1, -1)])
    # frestas de entrada de ar (alto das 4 faces)
    ys = [-35.0 + SLOT_PITCH * k for k in range(15)]
    fr = []
    for v in ys:
        for sy in (1, -1):
            fr.append(box(v - SLIT / 2, sy * f - 2.5, v + SLIT / 2, sy * f + 2.5))      # faces y
        if abs(v) > PAD_Y + 2:
            for sx in (1, -1):
                fr.append(box(sx * f - 2.5, v - SLIT / 2, sx * f + 2.5, v + SLIT / 2))  # faces x
    banda = unary_union([anel, pads]).difference(unary_union(fr))
    cam = [(piso, 0.0, G_FLOOR), (anel, 0.0, G_SLOT_Z0), (banda, G_SLOT_Z0, G_SLOT_Z1),
           (unary_union([anel, pads]), G_RIM_Z0, G_H_BODY)]
    # alca: hastes que se inclinam a 45 graus ate quase se encontrarem, e uma barra
    for k in range(HANDLE_STEPS):
        hastes = unary_union([box(s * (42.0 - k) if s > 0 else -(46.0 - k), -PAD_Y, (s * (46.0 - k)) if s > 0 else -(42.0 - k), PAD_Y)
                              for s in (1, -1)])
        cam.append((hastes, G_H_BODY + k, G_H_BODY + k + 1))
    cam.append((box(-25.0, -PAD_Y, 25.0, PAD_Y), G_H_BODY + HANDLE_STEPS, G_H_BODY + HANDLE_STEPS + BAR_T))
    return cam


def tampa():
    flange = sq(CAP_L)
    alca = sq(HANDLE_L, HANDLE_W)
    return [(flange, 0.0, CAP_T), (alca, CAP_T, CAP_T + HANDLE_H)]


def clamp_furos(d):
    return unary_union([C(d / 2, sx * CLAMP, sy * CLAMP, 16) for sx in (-1, 1) for sy in (-1, 1)])


def adaptador():
    base = sq(AD_FLANGE).difference(C(AD_OPENING_D / 2)).difference(clamp_furos(CLAMP_D))
    ledge = sq(AD_ID + 2 * AD_WALL).difference(C(AD_LEDGE_D / 2)).difference(clamp_furos(CLAMP_D))
    parede = sq(AD_ID + 2 * AD_WALL).difference(sq(AD_ID))
    return [(base, 0.0, AD_BASE), (ledge, AD_BASE, AD_BASE + AD_LEDGE),
            (parede, AD_BASE + AD_LEDGE, AD_BASE + AD_LEDGE + AD_WALL_H)]


def duto(h=None):
    h = H_DUTO if h is None else h
    pe = sq(D_FOOT).difference(sq(D_IN)).difference(
        unary_union([C(D_FOOT_HOLE / 2, sx * D_FOOT_POS, sy * D_FOOT_POS, 16) for sx in (-1, 1) for sy in (-1, 1)]))
    tubo = sq(D_OUT).difference(sq(D_IN))
    z_saia = h - D_TOP_T - D_SKIRT
    cam = [(pe, 0.0, D_FOOT_T), (tubo, D_FOOT_T, z_saia)]
    furos = clamp_furos(CLAMP_PILOT)
    for j in range(D_SKIRT):
        meio = D_OUT + 2 * (j + 1)
        cam.append((sq(meio).difference(sq(D_IN)).difference(furos), z_saia + j, z_saia + j + 1))
    cam.append((sq(AD_FLANGE).difference(sq(D_IN)).difference(furos), h - D_TOP_T, h))
    return cam


FAN_REAL = 25.1                          # medido com paquimetro (Delta AUB0912VH e' a versao fina; FAN_T=38 foi premissa errada do duto)
LUVA_H, LUVA_WALL = FAN_REAL - 0.5, 1.2  # 0,5 mm a menos que o cooler: o cordao de silicone preenche
LUVA_NOTCH_W, LUVA_NOTCH_D = 10.0, 10.0  # entalhe aberto na base para o cabo do cooler


def luva():
    """Luva de vedacao: quadrado 114 (igual aos flanges), parede 1,2 mm, fecha a cintura do cooler.
    Os parafusos (CLAMP=53, raio 2) ficam por dentro: folga = CLAMP + 2 ate a parede interna."""
    anel = sq(AD_FLANGE).difference(sq(AD_FLANGE - 2 * LUVA_WALL))
    entalhe = box(-LUVA_NOTCH_W / 2, AD_FLANGE / 2 - LUVA_WALL - 1.0, LUVA_NOTCH_W / 2, AD_FLANGE / 2 + 1.0)
    # o cabo do cooler sai pelo lado do adesivo (lado da saida do ar), que fica para baixo: entalhe na borda de baixo
    return [(anel.difference(entalhe), 0.0, LUVA_NOTCH_D), (anel, LUVA_NOTCH_D, LUVA_H)]


def pe(h=40.0):
    """Pe do piso: Ø24 com aba Ø32 x 2 (cola no vidro com fita dupla-face); topo plano para o MDF."""
    return [(C(16.0), 0.0, 2.0), (C(12.0), 2.0, h)]


def anel_borda():
    """Anel de borda Ø200/Ø192 x 4 entre rolos: toca so' a borda externa (igual em todas as marcas);
    6 ranhuras (10 mm) por onde o ar sai; base continua de 0,8 mm mantem tudo numa peca."""
    anel = C(100.0, n=96).difference(C(96.0, n=96))
    from shapely.affinity import rotate
    ran = unary_union([rotate(box(90.0, -5.0, 105.0, 5.0), k * 60.0, origin=(0, 0)) for k in range(6)])
    return [(anel, 0.0, 0.8), (anel.difference(ran), 0.8, 4.0)]


def main():
    saidas = {"anel-borda.stl": anel_borda(), "pe-piso.stl": pe(float(os.environ.get("FEET_H", 40.0))), "gaveta.stl": gaveta(), "tampa-gaveta.stl": tampa(), "adaptador-gaveta.stl": adaptador(), "duto.stl": duto(), "luva-cooler.stl": luva()}
    for nome, cam in saidas.items():
        gb.gravar(malha(cam), os.path.join(STL_DIR, nome))
        v = volume(cam)
        alt = max(z1 for _, _, z1 in cam)
        print(f"{nome}: altura {alt:.1f} mm, volume solido {v:.1f} cm3 (~{v * 1.24:.0f} g a 100%, ~{v * 1.24 * 0.5:.0f} g reais)")
    v_sil = (G_IN ** 2 * (142.0 - G_FLOOR)) / 1e6 * 1000 / 1000
    print(f"silica: {G_IN:.1f}x{G_IN:.1f} x {142.0 - G_FLOOR:.0f} mm = {G_IN ** 2 * (142.0 - G_FLOOR) / 1e6:.2f} L (~{G_IN ** 2 * (142.0 - G_FLOOR) / 1e6 * 0.72:.2f} kg)")
    print(f"PLATE_TOP={PLATE_TOP:.0f}: duto {H_DUTO:.0f} mm de altura (topo do duto z={Z_DUTO_TOP:.0f}); gaveta base z={Z_DUTO_TOP + GAV_BOTTOM_ABOVE_DUTO:.0f}, "
          f"topo da alca z={Z_DUTO_TOP + GAV_BOTTOM_ABOVE_DUTO + G_TOTAL:.0f}; tampa por baixo em z={LID_UNDER:.0f}")
    print(f"folga gaveta-luva: {(AD_ID - G_OUT) / 2:.2f} mm por lado | furo de fixacao x parede da luva: {CLAMP - CLAMP_D / 2 - (AD_ID / 2 + AD_WALL):.2f} mm")
    print(f"abertura da tampa T 100: folga {(100 - G_OUT) / 2:.1f} mm por lado; flange {CAP_L} cobre {(CAP_L - 100) / 2:.0f} mm de cada lado")
    previa()


def previa():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(1, 2, figsize=(15, 9), gridspec_kw={"width_ratios": [1.1, 1]})
    a = ax[0]
    zb = Z_DUTO_TOP + GAV_BOTTOM_ABOVE_DUTO

    def R(x0, x1, z0, z1, fc, hatch=None, lw=0.6, ls="-"):
        a.add_patch(Rectangle((x0, z0), x1 - x0, z1 - z0, fc=fc, ec="k", lw=lw, hatch=hatch, ls=ls))
    R(-60, 60, PLATE_TOP - 6, PLATE_TOP, "#9a9a9a")                         # MDF 6
    R(-D_FOOT / 2, -D_IN / 2, PLATE_TOP, PLATE_TOP + 3, "#d8d8d8"); R(D_IN / 2, D_FOOT / 2, PLATE_TOP, PLATE_TOP + 3, "#d8d8d8")
    R(-D_OUT / 2, -D_IN / 2, PLATE_TOP + 3, Z_DUTO_TOP - 14, "#d8d8d8"); R(D_IN / 2, D_OUT / 2, PLATE_TOP + 3, Z_DUTO_TOP - 14, "#d8d8d8")
    R(-AD_FLANGE / 2, -D_IN / 2, Z_DUTO_TOP - 3, Z_DUTO_TOP, "#d8d8d8"); R(D_IN / 2, AD_FLANGE / 2, Z_DUTO_TOP - 3, Z_DUTO_TOP, "#d8d8d8")
    R(-46, 46, Z_DUTO_TOP, Z_DUTO_TOP + FAN_T, "#ececec")                   # cooler
    R(-AD_FLANGE / 2, -AD_OPENING_D / 2, Z_DUTO_TOP + FAN_T, Z_DUTO_TOP + FAN_T + 3, "#d8d8d8"); R(AD_OPENING_D / 2, AD_FLANGE / 2, Z_DUTO_TOP + FAN_T, Z_DUTO_TOP + FAN_T + 3, "#d8d8d8")
    R(-48.6, -44, Z_DUTO_TOP + FAN_T + 3, Z_DUTO_TOP + FAN_T + 6, "#bdbdbd"); R(44, 48.6, Z_DUTO_TOP + FAN_T + 3, Z_DUTO_TOP + FAN_T + 6, "#bdbdbd")
    R(-48.6, -47, Z_DUTO_TOP + FAN_T + 6, Z_DUTO_TOP + FAN_T + 26, "#bdbdbd"); R(47, 48.6, Z_DUTO_TOP + FAN_T + 6, Z_DUTO_TOP + FAN_T + 26, "#bdbdbd")
    R(-G_IN / 2, G_IN / 2, zb + G_FLOOR, zb + 142, "white", hatch="....", lw=0.3)   # silica
    R(-46, -44.4, zb, zb + G_H_BODY, "k", lw=0.2); R(44.4, 46, zb, zb + G_H_BODY, "k", lw=0.2)
    R(-G_IN / 2, G_IN / 2, zb, zb + G_FLOOR, "#9a9a9a", lw=0.3)
    R(-46, -42, zb + G_SLOT_Z0, zb + G_H_BODY, "#6a6a6a", lw=0.3); R(42, 46, zb + G_SLOT_Z0, zb + G_H_BODY, "#6a6a6a", lw=0.3)
    for s in (-1, 1):                                                       # alca
        a.plot([s * 44, s * 23, s * 23], [zb + G_H_BODY, zb + G_H_BODY + 21, zb + G_H_BODY + 21], "k", lw=1.2)
    R(-25, 25, zb + G_H_BODY + 21, zb + G_H_BODY + 26, "#6a6a6a", lw=0.5)
    R(-100, -50, LID_UNDER, LID_UNDER + 6, "#b5b5b5"); R(50, 100, LID_UNDER, LID_UNDER + 6, "#b5b5b5")   # MDF tampa T (abertura 100)
    R(-60, 60, LID_UNDER + 6, LID_UNDER + 9, "white", hatch="xxxx")                                      # flange da tampa
    R(-35, 35, LID_UNDER + 9, LID_UNDER + 21, "white", hatch="xxxx")
    a.set_xlim(-115, 115); a.set_ylim(PLATE_TOP - 15, LID_UNDER + 40); a.set_aspect("equal")
    a.set_title(f"Corte do conjunto (z a partir do fundo externo; piso a {PLATE_TOP:.0f} mm)\nduto {H_DUTO:.0f} + cooler 38 + adaptador + gaveta {G_TOTAL:.0f}", fontsize=9)
    a.tick_params(labelsize=7)
    a.annotate("", xy=(105, PLATE_TOP), xytext=(105, Z_DUTO_TOP), arrowprops=dict(arrowstyle="<->", lw=0.6))
    a.text(108, (PLATE_TOP + Z_DUTO_TOP) / 2, f"duto {H_DUTO:.0f}", rotation=90, va="center", fontsize=8)
    a.text(108, Z_DUTO_TOP + 19, "cooler 38", rotation=90, va="center", fontsize=8)
    a.text(108, zb + G_TOTAL / 2, f"gaveta {G_TOTAL:.0f}", rotation=90, va="center", fontsize=8)
    a.text(0, zb + 150 - 4, "frestas de entrada", ha="center", fontsize=7)
    a.text(0, zb + 70, "silica ate z=142 da gaveta", ha="center", fontsize=7, bbox=dict(fc="white", ec="none", pad=0.4))
    b = ax[1]
    b.set_aspect("equal"); b.axis("off")
    g = gaveta()
    from shapely.affinity import translate
    import matplotlib.patches as mp
    from matplotlib.path import Path

    def draw(axx, geom, fc, dx=0.0, dy=0.0):
        for p in gb.poligonos(translate(geom, dx, dy)):
            verts, codes = [], []
            for ring in [p.exterior, *p.interiors]:
                co = list(ring.coords)
                verts += co
                codes += [Path.MOVETO] + [Path.LINETO] * (len(co) - 2) + [Path.CLOSEPOLY]
            axx.add_patch(mp.PathPatch(Path(verts, codes), fc=fc, ec="k", lw=0.5))
    draw(b, g[0][0], "#d8d8d8", -60, 60)                                    # fundo da gaveta (grelha)
    draw(b, g[2][0], "#d8d8d8", 60, 60)                                     # banda de frestas
    ad = adaptador()
    draw(b, ad[0][0], "#d8d8d8", -60, -60)
    draw(b, duto()[0][0], "#d8d8d8", 60, -60)
    b.text(-60, 5, "grelha do fundo da gaveta", ha="center", fontsize=8)
    b.text(60, 5, "frestas do alto da gaveta (4 faces)", ha="center", fontsize=8)
    b.text(-60, -128, "base do adaptador (clamp nos 4 cantos)", ha="center", fontsize=8)
    b.text(60, -128, "flange de baixo do duto (parafusos no MDF)", ha="center", fontsize=8)
    b.set_xlim(-125, 125); b.set_ylim(-135, 125)
    fig.tight_layout()
    fig.savefig(os.path.join(DES_DIR, "previa-gaveta.png"), dpi=100)


if __name__ == "__main__":
    main()
