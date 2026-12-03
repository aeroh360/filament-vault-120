"""Piso impresso: placas de teste 1 e 2 e o pe com pinos. So' previa plana (STL com a opcao --stl).

Placa modelada na posicao de impressao: face de cima na mesa (z=0), nervuras para cima.
XY de impressao = (x, u) da planta (gerar_planta_fundo.py), sem espelhar.
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path
from shapely.affinity import translate
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
import gerar_gaveta as g

SKIN, T = 3.0, 8.0                      # pele; espessura total
FOLGA = 0.15                            # folga de cada lado da emenda
PIN_D, PIN_H, HOLE_D, HOLE_DEPTH, PIN_OFF = 5.0, 4.0, 5.4, 4.5, 10.0
FOOT_H = 46.0 - T                       # topo do piso continua 46 mm acima do vidro: 38 (32 sobre remendo)
PES = [(20, 55.5), (100, 55.5), (20, 141.5), (100, 223), (20, 223), (248, 60), (221, 141.5), (423, 141.5), (426.3, 60)]
FUROS = [g.C(30, x, 141.5) for x in (271, 475, 679)]
JANELA = box(43, 101.5, 123, 181.5)
PARAF = [g.C(1.25, 83 + sx * 60, 141.5 + sy * 60, 12) for sx in (-1, 1) for sy in (-1, 1)]
PLACAS = {"placa-1": (0.0, 248.0), "placa-2": (248.0, 426.3)}     # fileira u = 0..141,5


def placa(x0, x1):
    cont = box(x0 + (FOLGA if x0 else 0), 0, x1 - FOLGA, 141.5 - FOLGA)
    if not x0:
        cont = cont.difference(Polygon([(0, 0), (12, 0), (0, 12)]))           # chanfro do canto
    vaz = unary_union([JANELA, *FUROS])
    forma = cont.difference(vaz).difference(unary_union(PARAF))
    borda = forma.difference(forma.buffer(-3.0))
    grade = unary_union([box(x - 1, -5, x + 1, 150) for x in np.arange(x0 + 40, x1 - 15, 40)] +
                        [box(x0 - 5, u - 1, x1 + 5, u + 1) for u in (40, 80, 115)])
    apoios = unary_union([g.C(20, x, u) for x, u in PES] + [g.C(6, *p.centroid.coords[0]) for p in PARAF])
    nerv = unary_union([borda, grade, apoios]).intersection(forma)
    pinos = unary_union([g.C(HOLE_D / 2, x + a, u + b, 12) for x, u in PES
                         for a in (-PIN_OFF, PIN_OFF) for b in (-PIN_OFF, PIN_OFF)])
    return [(forma, 0.0, SKIN), (nerv, SKIN, T - HOLE_DEPTH), (nerv.difference(pinos), T - HOLE_DEPTH, T)]


def pe(h=FOOT_H):
    cam = [(g.C(16), 0.0, 2.0), (g.C(12), 2.0, h - 10)]
    cam += [(g.C(12 + k + 1), h - 10 + k, h - 9 + k) for k in range(8)]          # cone de 45 graus, sem suporte
    cam.append((g.C(20), h - 2, h))
    cam.append((unary_union([g.C(PIN_D / 2, a, b, 12) for a in (-PIN_OFF, PIN_OFF) for b in (-PIN_OFF, PIN_OFF)]), h, h + PIN_H))
    return cam


def desenhar(ax, geom, **kw):
    for p in getattr(geom, "geoms", [geom]):
        v, c = [], []
        for anel, sentido in [(p.exterior, 1)] + [(i, -1) for i in p.interiors]:
            q = np.asarray(anel.coords)
            area = np.sum(q[:-1, 0] * q[1:, 1] - q[1:, 0] * q[:-1, 1])
            q = q if np.sign(area) == sentido else q[::-1]
            v += list(q); c += [Path.MOVETO] + [Path.LINETO] * (len(q) - 2) + [Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(v, c), **kw))


def main():
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(15, 5.2), gridspec_kw={"width_ratios": [3.4, 1]})
    for x0, x1 in PLACAS.values():
        dx = 14 if x0 else 0
        forma, nerv, furada = (translate(c[0], dx) for c in placa(x0, x1))
        desenhar(ax, forma, fc="white", ec="k", lw=1.2)
        desenhar(ax, furada, fc="#8c8c8c", ec="k", lw=0.5)
    for t, xy in [("PLACA 1  (248 x 142)", (124, -9)), ("PLACA 2  (178 x 142)", (351, -9)), ("janela do duto", (83, 123)),
                  ("meio furo" + chr(10) + "da torre", (285, 124))]:
        ax.text(*xy, t, ha="center", fontsize=10, bbox=dict(fc="white", ec="none", pad=1))
    ax.set_xlim(-8, 450); ax.set_ylim(150, -20); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("Vistas por BAIXO: cinza = nervura e apoio (5 mm de altura), branco = pele de 3 mm", fontsize=11)
    h = FOOT_H
    for geom in [box(-16, 0, 16, 2), box(-12, 2, 12, h - 10), Polygon([(-12, h - 10), (12, h - 10), (20, h - 2), (-20, h - 2)]),
                 box(-20, h - 2, 20, h), box(-12.5, h, -7.5, h + 4), box(7.5, h, 12.5, h + 4)]:
        desenhar(ax2, geom, fc="#8c8c8c", ec="k", lw=0.8)
    for t, y in [("pinos 5 x 4 mm", h + 8), ("topo 40 mm", h - 6), ("corpo 24 mm", h / 2), ("base 32 mm", -5)]:
        ax2.text(24, y, t, fontsize=10, va="center")
    ax2.set_xlim(-25, 62); ax2.set_ylim(-10, h + 14); ax2.set_aspect("equal"); ax2.axis("off")
    ax2.set_title("Pe, visto de lado (38 ou 32 mm)", fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(g.DES_DIR, "previa-piso-teste.png"), dpi=120)
    for nome, cam in [(n, placa(*v)) for n, v in PLACAS.items()] + [("pe-pino-38", pe()), ("pe-pino-32", pe(FOOT_H - 6))]:
        print(f"{nome}: solido {g.volume(cam):.0f} cm3 (~{g.volume(cam) * 1.24:.0f} g a 100%)")
        if "--stl" in sys.argv:
            g.gb.gravar(g.malha(cam), os.path.join(g.STL_DIR, nome + ".stl"))


if __name__ == "__main__":
    main()
