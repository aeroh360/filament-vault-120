"""Piso impresso: 8 placas e os pes com pinos. So' previa plana (STL com a opcao --stl).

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
# lista unica dos 17 pes (a planta do fundo importa daqui). Os dois sobre o remendo B sao os de 32 mm.
PES = [(20, 55.5), (100, 55.5), (20, 141.5), (20, 223), (100, 223), (248, 60), (221, 141.5), (248, 223),
       (426.3, 60), (423, 141.5), (426.3, 223)] + [(x, u) for x in (604.7, 763) for u in (60, 141.5, 223)]
PES_BAIXOS = [(20, 55.5), (100, 55.5)]
FUROS = [g.C(30, x, 141.5) for x in (271, 475, 679)]
JANELA = box(43, 101.5, 123, 181.5)
PARAF = [g.C(1.25, 83 + sx * 60, 141.5 + sy * 60, 12) for sx in (-1, 1) for sy in (-1, 1)]
COMP, LARG, MEIO = 783.0, 283.0, 141.5
COLUNAS = [(0.0, 248.0), (248.0, 426.3), (426.3, 604.7), (604.7, 783.0)]
# 1 a 4: fileira da parede direita (u = 0..141,5); 5 a 8: a outra fileira
PLACAS = {f"placa-{1 + i + 4 * f}": (x0, x1, f) for f in (0, 1) for i, (x0, x1) in enumerate(COLUNAS)}


def placa(x0, x1, fileira=0):
    u0, u1 = (MEIO + FOLGA, LARG - FOLGA) if fileira else (0.0, MEIO - FOLGA)
    cont = box(x0 + (FOLGA if x0 else 0), u0, x1 - FOLGA, u1)
    for cx, cu in [(0, 0), (0, LARG), (COMP, 0), (COMP, LARG)]:      # chanfro nos cantos do aquario (silicone)
        sx, su = (1 if cx == 0 else -1), (1 if cu == 0 else -1)
        cont = cont.difference(Polygon([(cx - sx, cu - su), (cx + 13 * sx, cu - su), (cx - sx, cu + 13 * su)]))
    vaz = unary_union([JANELA, *FUROS])
    forma = cont.difference(vaz).difference(unary_union(PARAF))
    borda = forma.difference(forma.buffer(-3.0))
    us = [LARG - v if fileira else v for v in (40, 80, 115)]
    grade = unary_union([box(x - 1, -5, x + 1, 290) for x in np.arange(x0 + 40, x1 - 15, 40)] +
                        [box(x0 - 5, u - 1, x1 + 5, u + 1) for u in us])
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
    fig, ax = plt.subplots(figsize=(15, 6.8))
    for nome, v in PLACAS.items():
        x0, x1, f = v
        dx, du = 12 * COLUNAS.index((x0, x1)), 12 * f
        forma, _, furada = (translate(c[0], dx, du) for c in placa(*v))
        desenhar(ax, forma, fc="white", ec="k", lw=1.0)
        desenhar(ax, furada, fc="#8c8c8c", ec="k", lw=0.4)
        ax.text((x0 + x1) / 2 + dx, du + (121 if not f else 162), nome.replace("-", " ").upper(), ha="center",
                fontsize=10, bbox=dict(fc="white", ec="none", pad=1))
    ax.set_xlim(-8, COMP + 44); ax.set_ylim(LARG + 20, -8); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("As 8 placas vistas por BAIXO (cinza = nervura e apoio, branco = pele). Parede do pano a esquerda.",
                 fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(g.DES_DIR, "previa-piso-teste.png"), dpi=110)
    for nome, cam in [(n, placa(*v)) for n, v in PLACAS.items()] + [("pe-pino-38", pe()), ("pe-pino-32", pe(FOOT_H - 6))]:
        print(f"{nome}: solido {g.volume(cam):.0f} cm3")
        if "--stl" in sys.argv:
            g.gb.gravar(g.malha(cam), os.path.join(g.STL_DIR, nome + ".stl"))


if __name__ == "__main__":
    main()
